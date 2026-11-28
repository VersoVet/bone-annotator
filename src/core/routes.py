"""Core FastAPI routes for health, status, and configuration.

Provides service health checks, dependency status, and configuration endpoints.
"""

import asyncio
import logging
from typing import Any

from fastapi import APIRouter, HTTPException
from fastapi.responses import HTMLResponse

logger = logging.getLogger(__name__)
router = APIRouter()

# Import app state from main
# This will be injected by the app initialization
_app_state: Any = None

# Preprocessing status cache (avoid spamming preprocessor on every poll)
_preproc_cache: dict[str, Any] = {"data": None, "ts": 0.0}
_PREPROC_CACHE_TTL = 15.0  # seconds


async def _get_preprocessing_status() -> dict[str, Any]:
    """Probe preprocessor health with short cache."""
    import time

    now = time.monotonic()
    if _preproc_cache["data"] and (now - _preproc_cache["ts"]) < _PREPROC_CACHE_TTL:
        return _preproc_cache["data"]

    from src.config import get_preprocessing_config

    config = get_preprocessing_config()
    result: dict[str, Any] = {
        "mode": config["mode"],
        "host": config["remote_host"],
        "port": config["remote_port"],
        "reachable": False,
        "workers": config["n_workers"],
    }

    if config["mode"] != "remote":
        result["status"] = "local"
        _preproc_cache.update(data=result, ts=now)
        return result

    try:
        import httpx

        async with httpx.AsyncClient(timeout=httpx.Timeout(3.0)) as client:
            resp = await client.get(f"http://{config['remote_host']}:{config['remote_port']}/health")
            if resp.status_code == 200:
                glia = resp.json()
                result["reachable"] = True
                result["status"] = "ready"
                result["hostname"] = glia.get("hostname", "")
                result["pipelines_ok"] = glia.get("pipelines_accessible", False)
                result["bonestore_ok"] = glia.get("bonestore_accessible", False)
    except Exception:
        result["status"] = "unreachable"

    _preproc_cache.update(data=result, ts=now)
    return result


def set_app_state(app_state: Any) -> None:
    """Set the app state reference for use in routes.

    Args:
        app_state: The AppState instance from main.py
    """
    global _app_state
    _app_state = app_state


@router.get("/health")
async def health() -> dict:
    """Endpoint de santé du service.

    Returns:
        Dictionnaire avec statut et état des dépendances.

    Raises:
        HTTPException: Si app_state non initialisé ou aucune dépendance disponible.
    """
    if not _app_state:
        raise HTTPException(status_code=503, detail="app_state_not_initialized")

    # Toutes les dépendances manquantes → unhealthy
    if not (_app_state.postgres_ready or _app_state.pgvector_ready or _app_state.bonestore_ready):
        raise HTTPException(status_code=503, detail="no_dependencies_ready")

    status = "healthy"

    # Au moins une dépendance critique manquante → degraded
    if not (_app_state.postgres_ready and _app_state.pgvector_ready):
        status = "degraded"

    from . import __version__

    # Probe preprocessor (non-blocking, cached)
    preprocessing = await _get_preprocessing_status()

    return {
        "status": status,
        "version": __version__,
        "dependencies": {
            "bonestore": _app_state.bonestore_ready,
            "postgres": _app_state.postgres_ready,
            "pgvector": _app_state.pgvector_ready,
            "cvat": _app_state.cvat_ready,
            "redis": _app_state.redis_ready,
        },
        "preprocessing": preprocessing,
    }


@router.get("/ready")
async def ready() -> dict:
    """Endpoint de readiness pour orchestration.

    Returns:
        Statut de disponibilité du service.

    Raises:
        HTTPException: Si app_state non initialisé.
    """
    if not _app_state:
        raise HTTPException(status_code=503, detail="app_state_not_initialized")

    all_ready = all(
        [
            _app_state.bonestore_ready,
            _app_state.postgres_ready,
            _app_state.pgvector_ready,
        ]
    )
    status = "ready" if all_ready else "not_ready"
    return {"status": status}


@router.get("/api/status")
async def status() -> dict:
    """Endpoint de statut détaillé.

    Returns:
        État détaillé de l'application et des modules.

    Raises:
        HTTPException: Si app_state non initialisé.
    """
    if not _app_state:
        raise HTTPException(status_code=503, detail="app_state_not_initialized")

    from . import __version__

    return {
        "service": "bone-annotator",
        "version": __version__,
        "status": "development",
        "dependencies": {
            "bonestore": "✓" if _app_state.bonestore_ready else "✗",
            "postgres": "✓" if _app_state.postgres_ready else "✗",
            "pgvector": "✓" if _app_state.pgvector_ready else "✗",
            "cvat": "✓" if _app_state.cvat_ready else "✗",
            "redis": "✓" if _app_state.redis_ready else "✗",
        },
    }


@router.get("/")
async def root() -> dict:
    """Endpoint racine — informations générales du service."""
    from . import __version__

    return {
        "service": "bone-annotator",
        "version": __version__,
        "description": "Annotation des images d'os nus (fluoroscopie 360°)",
        "docs": "/docs",
        "status": "/api/status",
    }


@router.post("/api/working")
async def working_signal() -> dict:
    """Signal un traitement en cours pour le Dashboard Onyx.

    Returns:
        Confirmation du signal WORKING.

    Raises:
        HTTPException: Si app_state non initialisé.
    """
    if not _app_state:
        raise HTTPException(status_code=503, detail="app_state_not_initialized")

    if _app_state.onyx_client:
        try:
            await _app_state.onyx_client.working()
        except Exception as e:
            logger.warning("⚠ Failed to send WORKING signal: %s", e)

    return {"status": "working_signaled"}


@router.get("/cron")
async def cron_tasks() -> dict:
    """Endpoint GET /cron — Liste et statut des tâches cron.

    Returns:
        Configuration des tâches cron définies dans cron.json.
    """
    return {
        "tasks": [
            {
                "id": "daily-health-check",
                "name": "Daily Health Check",
                "schedule": "0 0 * * *",
                "enabled": True,
                "description": "Vérification quotidienne de la santé du skill",
            },
            {
                "id": "hourly-sync-ingestion",
                "name": "Hourly Ingestion Sync",
                "schedule": "0 * * * *",
                "enabled": True,
                "description": "Synchronisation toutes les heures du registre d'ingestion",
            },
        ],
        "total": 2,
        "enabled": 2,
    }


@router.get("/api/config")
async def config_endpoint() -> dict:
    """Endpoint de configuration des dépendances externes.

    Returns:
        Dictionnaire avec configuration de toutes les dépendances.
    """
    from src.config import (
        BONESTORE_ROOT,
        get_cvat_config,
        get_dashboard_config,
        get_imaging_config,
        get_ml_compute_config,
        get_pgvector_config,
        get_postgres_config,
        get_redis_config,
    )

    from . import __version__

    return {
        "service": "bone-annotator",
        "version": __version__,
        "bonestore": {"root": BONESTORE_ROOT},
        "postgres": get_postgres_config(),
        "pgvector": get_pgvector_config(),
        "cvat": {**get_cvat_config(), "password": "***"},
        "ml_compute": get_ml_compute_config(),
        "redis": get_redis_config(),
        "imaging": get_imaging_config(),
        "dashboard": get_dashboard_config(),
    }


@router.get("/api/dependencies")
async def dependencies_endpoint() -> dict:
    """Endpoint détaillé de l'état de toutes les dépendances.

    Returns:
        État de chaque dépendance avec détails.

    Raises:
        HTTPException: Si app_state non initialisé.
    """
    if not _app_state:
        raise HTTPException(status_code=503, detail="app_state_not_initialized")

    from src.config import check_all_dependencies

    deps_status = await check_all_dependencies()
    critical = ["postgres", "pgvector"]
    critical_ready = all(deps_status.get(dep) for dep in critical)

    return {
        "service": "bone-annotator",
        "timestamp": __import__("datetime").datetime.utcnow().isoformat(),
        "dependencies": {
            "bonestore": {"ready": _app_state.bonestore_ready, "critical": False},
            "postgres": {"ready": _app_state.postgres_ready, "critical": True},
            "pgvector": {"ready": _app_state.pgvector_ready, "critical": True},
            "cvat": {"ready": _app_state.cvat_ready, "critical": False},
            "redis": {"ready": _app_state.redis_ready, "critical": False},
        },
        "critical_ready": critical_ready,
        "overall_health": "healthy" if critical_ready else "degraded",
    }


@router.get("/pages")
async def get_pages() -> list[dict]:
    """Declare UI pages for the Onyx portal."""
    return [
        {"id": "main", "label": "Dashboard", "path": "/annotate/", "icon": "home", "order": 0},
        {"id": "annotations", "label": "Annotations", "path": "/annotate/annotations", "icon": "edit", "order": 1},
        {"id": "landmarks", "label": "Landmarks 2D", "path": "/annotate/landmarks", "icon": "target", "order": 2},
        {"id": "learning", "label": "Learning", "path": "/annotate/learning", "icon": "brain", "order": 3},
        {"id": "settings", "label": "Settings", "path": "/annotate/settings", "icon": "settings", "order": 4},
    ]


@router.get("/annotate/")
async def annotate_page() -> HTMLResponse:
    """Dashboard principal d'annotation."""
    try:
        from pathlib import Path

        index_path = Path(__file__).resolve().parent.parent.parent / "static" / "index.html"
        return HTMLResponse(content=index_path.read_text())
    except Exception as e:
        logger.error("Failed to load index.html: %s", e)
        return HTMLResponse(content="<html><body>Dashboard not available</body></html>")


@router.get("/annotate/learning")
async def learning_page() -> HTMLResponse:
    """Learning progress dashboard (BoneSeg suivi)."""
    try:
        from pathlib import Path

        path = Path(__file__).resolve().parent.parent.parent / "static" / "learning.html"
        return HTMLResponse(content=path.read_text())
    except Exception as e:
        logger.error("Failed to load learning.html: %s", e)
        return HTMLResponse(content="<html><body>Learning dashboard unavailable</body></html>")


@router.get("/annotate/settings")
async def settings_page() -> HTMLResponse:
    """Settings page for imaging treatment and dashboard config."""
    try:
        from pathlib import Path

        path = Path(__file__).resolve().parent.parent.parent / "static" / "settings.html"
        return HTMLResponse(content=path.read_text())
    except Exception as e:
        logger.error("Failed to load settings.html: %s", e)
        return HTMLResponse(content="<html><body>Settings not available</body></html>")


@router.get("/annotate/annotations")
async def annotations_page() -> HTMLResponse:
    """Page de gestion des taches d'annotation."""
    try:
        from pathlib import Path

        path = Path(__file__).resolve().parent.parent.parent / "static" / "annotations.html"
        return HTMLResponse(content=path.read_text())
    except Exception as e:
        logger.error("Failed to load annotations.html: %s", e)
        return HTMLResponse(content="<html><body>Page not available</body></html>")


@router.get("/annotate/landmarks")
async def landmarks_page() -> HTMLResponse:
    """Page d'annotation de landmarks 2D."""
    try:
        from pathlib import Path

        path = Path(__file__).resolve().parent.parent.parent / "static" / "landmarks.html"
        return HTMLResponse(content=path.read_text())
    except Exception as e:
        logger.error("Failed to load landmarks.html: %s", e)
        return HTMLResponse(content="<html><body>Page not available</body></html>")


@router.get("/api/training/status")
async def training_status() -> dict:
    """État des tâches de training en cours.

    Returns:
        Dict avec liste des jobs de training.
    """
    # Placeholder - intégration avec ml-compute en Phase suivante
    return {
        "jobs": [],
        "total_running": 0,
        "total_completed": 0,
    }


@router.get("/api/annotations")
async def list_annotations(limit: int = 100, offset: int = 0) -> dict:
    """Lister les annotations avec filtrage.

    Args:
        limit: Nombre d'annotations max à retourner.
        offset: Décalage pour pagination.

    Returns:
        Liste des annotations et statuts.
    """
    # Placeholder - intégration avec PostgreSQL en Phase suivante
    return {
        "annotations": [],
        "total": 0,
        "limit": limit,
        "offset": offset,
    }


@router.get("/api/events")
async def events_stream():
    """Stream d'événements SSE pour updates en temps réel.

    Returns:
        Streaming Response avec événements.
    """
    from fastapi.responses import StreamingResponse

    async def event_generator():
        # Placeholder - implémentation réelle en Phase 4
        while True:
            data = (
                f'data: {{"type": "ping", "timestamp": "{__import__("datetime").datetime.utcnow().isoformat()}"}}\n\n'
            )
            yield data
            await asyncio.sleep(10)

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache"},
    )

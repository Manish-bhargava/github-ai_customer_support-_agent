from __future__ import annotations

import uvicorn

from customer_support_agent.api.app_factory import create_app
from customer_support_agent.core.settings import get_settings

app = create_app()

if __name__ == "__main__":
    import os

    settings = get_settings()
    port = int(os.environ.get("PORT", settings.api_port))
    uvicorn.run("main:app", host=settings.api_host, port=port, reload=False)
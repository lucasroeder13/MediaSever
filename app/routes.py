from typing import Optional
import media

class MediaEndpoint:
    def __init__(self, app):
        self.app = app
        self.register_routes()
        self.media_service = media.MediaService()

    def register_routes(self):
        @self.app.get("/media")
        async def get_media(searchQuery: Optional[str] = None):
            return self.media_service.fetch_media(searchQuery)

        @self.app.post("/media/scan")
        async def scan_media():
            self.media_service.scan_for_new_media()
            return {"status": "scan initiated"}
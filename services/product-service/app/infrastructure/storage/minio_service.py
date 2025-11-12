"""MinIO Storage Service for file uploads."""
import uuid
from pathlib import Path
from typing import Optional
import logging
from minio import Minio
from minio.error import S3Error
from app.config import settings

logger = logging.getLogger(__name__)


class MinIOService:
    """Service for MinIO object storage."""

    def __init__(self):
        self.client = Minio(
            settings.MINIO_ENDPOINT,
            access_key=settings.MINIO_ACCESS_KEY,
            secret_key=settings.MINIO_SECRET_KEY,
            secure=settings.MINIO_SECURE,
        )
        self.bucket_name = settings.MINIO_BUCKET_NAME
        self._ensure_bucket()

    def _ensure_bucket(self):
        """Ensure bucket exists."""
        try:
            if not self.client.bucket_exists(self.bucket_name):
                self.client.make_bucket(self.bucket_name)
                logger.info(f"Created bucket: {self.bucket_name}")
        except S3Error as e:
            logger.error(f"MinIO bucket error: {e}")

    async def upload_file(self, file, folder: str = "") -> str:
        """Upload file to MinIO and return URL."""
        try:
            file_ext = Path(file.filename).suffix if hasattr(file, 'filename') else '.jpg'
            unique_filename = f"{uuid.uuid4()}{file_ext}"
            object_name = f"{folder}/{unique_filename}" if folder else unique_filename

            # Upload
            file_data = await file.read() if hasattr(file, 'read') else file
            from io import BytesIO
            self.client.put_object(
                bucket_name=self.bucket_name,
                object_name=object_name,
                data=BytesIO(file_data),
                length=len(file_data),
                content_type=getattr(file, 'content_type', 'application/octet-stream'),
            )

            url = f"http://{settings.MINIO_ENDPOINT}/{self.bucket_name}/{object_name}"
            logger.info(f"Uploaded file: {url}")
            return url

        except Exception as e:
            logger.error(f"Upload failed: {e}")
            raise

    async def delete_file(self, url: str):
        """Delete file from MinIO."""
        try:
            object_name = url.split(f"{self.bucket_name}/")[1]
            self.client.remove_object(self.bucket_name, object_name)
            logger.info(f"Deleted file: {object_name}")
        except Exception as e:
            logger.error(f"Delete failed: {e}")
            raise


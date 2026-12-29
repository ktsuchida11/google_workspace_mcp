from unittest.mock import MagicMock

import pytest

from gdrive.drive_helpers import FOLDER_MIME_TYPE, resolve_folder_id


@pytest.mark.asyncio
async def test_root_alias_is_not_looked_up():
    """With the drive.file scope, files.get("root") returns 404."""
    service = MagicMock()

    assert await resolve_folder_id(service, "root") == "root"
    service.files.assert_not_called()


@pytest.mark.asyncio
async def test_other_ids_are_still_checked():
    service = MagicMock()
    service.files().get().execute.return_value = {
        "id": "folder1",
        "mimeType": FOLDER_MIME_TYPE,
    }

    assert await resolve_folder_id(service, "folder1") == "folder1"

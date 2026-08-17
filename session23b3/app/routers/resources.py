from fastapi import APIRouter, Depends, HTTPException, status
from app.db.mock_data import RESOURCES
from app.dependencies.auth import get_current_user
from app.dependencies.permissions import require_admin
from app.schemas.resource import ResourceCreateSchema

router = APIRouter(prefix="/resources", tags=["Resources"])

@router.get("")
def list_resources(current_user: dict = Depends(get_current_user)):
    if current_user["role"] == "admin":
        return list(RESOURCES.values())
    return [r for r in RESOURCES.values() if r["is_published"]]

@router.get("/{resource_id}")
def get_resource_detail(resource_id: int, current_user: dict = Depends(get_current_user)):
    resource = RESOURCES.get(resource_id)
    if not resource:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resource not found",
        )

    if current_user["role"] != "admin" and not resource["is_published"]:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resource not found",
        )

    return resource

@router.post("", status_code=status.HTTP_201_CREATED)
def create_resource(
    resource_data: ResourceCreateSchema,
    current_user: dict = Depends(require_admin),
):
    new_id = max(RESOURCES.keys(), default=0) + 1
    new_resource = {
        "id": new_id,
        "title": resource_data.title,
        "description": resource_data.description,
        "url": resource_data.url,
        "is_published": resource_data.is_published,
        "created_by": current_user["username"],
    }
    RESOURCES[new_id] = new_resource
    return new_resource

@router.patch("/{resource_id}/publish")
def publish_resource(
    resource_id: int,
    is_published: bool = True,
    current_user: dict = Depends(require_admin),
):
    resource = RESOURCES.get(resource_id)
    if not resource:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resource not found",
        )

    resource["is_published"] = is_published
    return resource

@router.delete("/{resource_id}")
def delete_resource(
    resource_id: int,
    current_user: dict = Depends(require_admin),
):
    resource = RESOURCES.get(resource_id)
    if not resource:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resource not found",
        )

    del RESOURCES[resource_id]
    return {"message": f"Resource {resource_id} has been deleted successfully"}

from pydantic import BaseModel


class FavoriteCreateRequest(
    BaseModel
):

    item_type: str

    title: str

    url: str
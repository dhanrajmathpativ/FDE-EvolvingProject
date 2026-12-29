"""Shared FastAPI dependencies."""

from typing import Annotated

from fastapi import Depends, Request

from sdc.services.desk import DeskService


def get_desk(request: Request) -> DeskService:
    return request.app.state.desk


Desk = Annotated[DeskService, Depends(get_desk)]

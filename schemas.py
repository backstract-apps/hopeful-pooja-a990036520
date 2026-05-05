from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Teams(BaseModel):
    name: Optional[str]=None
    country_code: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadTeams(BaseModel):
    name: Optional[str]=None
    country_code: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Players(BaseModel):
    team_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadPlayers(BaseModel):
    team_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Matches(BaseModel):
    team_home_id: Optional[Union[int, float]]=None
    team_away_id: Optional[Union[int, float]]=None
    format: Optional[str]=None
    match_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadMatches(BaseModel):
    team_home_id: Optional[Union[int, float]]=None
    team_away_id: Optional[Union[int, float]]=None
    format: Optional[str]=None
    match_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Deliveries(BaseModel):
    match_id: Optional[Union[int, float]]=None
    over_number: Optional[Union[int, float]]=None
    ball_number: Optional[Union[int, float]]=None
    runs_scored: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadDeliveries(BaseModel):
    match_id: Optional[Union[int, float]]=None
    over_number: Optional[Union[int, float]]=None
    ball_number: Optional[Union[int, float]]=None
    runs_scored: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTeams(BaseModel):
    name: Optional[str]=None
    country_code: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTeamsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    country_code: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDeliveries(BaseModel):
    match_id: Optional[Union[int, float]]=None
    over_number: Optional[Union[int, float]]=None
    ball_number: Optional[Union[int, float]]=None
    runs_scored: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDeliveriesId(BaseModel):
    id: Union[int, float] = Field(...)
    match_id: Optional[Union[int, float]]=None
    over_number: Optional[Union[int, float]]=None
    ball_number: Optional[Union[int, float]]=None
    runs_scored: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlayers(BaseModel):
    team_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPlayersId(BaseModel):
    id: Union[int, float] = Field(...)
    team_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMatches(BaseModel):
    team_home_id: Optional[Union[int, float]]=None
    team_away_id: Optional[Union[int, float]]=None
    format: Optional[str]=None
    match_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMatchesId(BaseModel):
    id: Union[int, float] = Field(...)
    team_home_id: Optional[Union[int, float]]=None
    team_away_id: Optional[Union[int, float]]=None
    format: Optional[str]=None
    match_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTeamsIdQueryParams(BaseModel):
    """Query parameter validation for get_teams_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTeamsIdQueryParams(BaseModel):
    """Query parameter validation for delete_teams_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDeliveriesIdQueryParams(BaseModel):
    """Query parameter validation for get_deliveries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDeliveriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_deliveries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPlayersIdQueryParams(BaseModel):
    """Query parameter validation for get_players_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePlayersIdQueryParams(BaseModel):
    """Query parameter validation for delete_players_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMatchesIdQueryParams(BaseModel):
    """Query parameter validation for get_matches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMatchesIdQueryParams(BaseModel):
    """Query parameter validation for delete_matches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True

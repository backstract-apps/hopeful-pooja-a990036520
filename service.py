from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_teams(request: Request, db: Session):

    query = db.query(models.Teams)

    teams_all = query.all()
    teams_all = (
        [new_data.to_dict() for new_data in teams_all] if teams_all else teams_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teams_all": teams_all},
    }
    return res


async def get_teams_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Teams)
    query = query.filter(and_(models.Teams.id == id))

    teams_one = query.first()

    teams_one = (
        (teams_one.to_dict() if hasattr(teams_one, "to_dict") else vars(teams_one))
        if teams_one
        else teams_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teams_one": teams_one},
    }
    return res


async def post_teams(
    request: Request,
    db: Session,
    raw_data: schemas.PostTeams,
):
    name: str = raw_data.name
    country_code: str = raw_data.country_code
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "country_code": country_code,
        "created_at_dt": created_at_dt,
    }
    new_teams = models.Teams(**record_to_be_added)
    db.add(new_teams)
    db.commit()
    db.refresh(new_teams)
    teams_inserted_record = new_teams.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teams_inserted_record": teams_inserted_record},
    }
    return res


async def put_teams_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTeamsId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    country_code: str = raw_data.country_code
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Teams)
    query = query.filter(and_(models.Teams.id == id))
    teams_edited_record = query.first()

    if teams_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "country_code": country_code,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(teams_edited_record, key, value)

        db.commit()

        db.refresh(teams_edited_record)

        teams_edited_record = (
            teams_edited_record.to_dict()
            if hasattr(teams_edited_record, "to_dict")
            else vars(teams_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teams_edited_record": teams_edited_record},
    }
    return res


async def delete_teams_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Teams)
    query = query.filter(and_(models.Teams.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        teams_deleted = record_to_delete.to_dict()
    else:
        teams_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teams_deleted": teams_deleted},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_deliveries(request: Request, db: Session):

    query = db.query(models.Deliveries)

    deliveries_all = query.all()
    deliveries_all = (
        [new_data.to_dict() for new_data in deliveries_all]
        if deliveries_all
        else deliveries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"deliveries_all": deliveries_all},
    }
    return res


async def get_deliveries_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Deliveries)
    query = query.filter(and_(models.Deliveries.id == id))

    deliveries_one = query.first()

    deliveries_one = (
        (
            deliveries_one.to_dict()
            if hasattr(deliveries_one, "to_dict")
            else vars(deliveries_one)
        )
        if deliveries_one
        else deliveries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"deliveries_one": deliveries_one},
    }
    return res


async def post_deliveries(
    request: Request,
    db: Session,
    raw_data: schemas.PostDeliveries,
):
    match_id: Union[int, float] = raw_data.match_id
    over_number: Union[int, float] = raw_data.over_number
    ball_number: Union[int, float] = raw_data.ball_number
    runs_scored: Union[int, float] = raw_data.runs_scored
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "match_id": match_id,
        "ball_number": ball_number,
        "over_number": over_number,
        "runs_scored": runs_scored,
        "created_at_dt": created_at_dt,
    }
    new_deliveries = models.Deliveries(**record_to_be_added)
    db.add(new_deliveries)
    db.commit()
    db.refresh(new_deliveries)
    deliveries_inserted_record = new_deliveries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"deliveries_inserted_record": deliveries_inserted_record},
    }
    return res


async def put_deliveries_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutDeliveriesId,
):
    id: Union[int, float] = raw_data.id
    match_id: Union[int, float] = raw_data.match_id
    over_number: Union[int, float] = raw_data.over_number
    ball_number: Union[int, float] = raw_data.ball_number
    runs_scored: Union[int, float] = raw_data.runs_scored
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Deliveries)
    query = query.filter(and_(models.Deliveries.id == id))
    deliveries_edited_record = query.first()

    if deliveries_edited_record:
        for key, value in {
            "id": id,
            "match_id": match_id,
            "ball_number": ball_number,
            "over_number": over_number,
            "runs_scored": runs_scored,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(deliveries_edited_record, key, value)

        db.commit()

        db.refresh(deliveries_edited_record)

        deliveries_edited_record = (
            deliveries_edited_record.to_dict()
            if hasattr(deliveries_edited_record, "to_dict")
            else vars(deliveries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"deliveries_edited_record": deliveries_edited_record},
    }
    return res


async def delete_deliveries_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Deliveries)
    query = query.filter(and_(models.Deliveries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        deliveries_deleted = record_to_delete.to_dict()
    else:
        deliveries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"deliveries_deleted": deliveries_deleted},
    }
    return res


async def get_players(request: Request, db: Session):

    query = db.query(models.Players)

    players_all = query.all()
    players_all = (
        [new_data.to_dict() for new_data in players_all] if players_all else players_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"players_all": players_all},
    }
    return res


async def get_players_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Players)
    query = query.filter(and_(models.Players.id == id))

    players_one = query.first()

    players_one = (
        (
            players_one.to_dict()
            if hasattr(players_one, "to_dict")
            else vars(players_one)
        )
        if players_one
        else players_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"players_one": players_one},
    }
    return res


async def post_players(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlayers,
):
    team_id: Union[int, float] = raw_data.team_id
    full_name: str = raw_data.full_name
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "team_id": team_id,
        "full_name": full_name,
        "created_at_dt": created_at_dt,
    }
    new_players = models.Players(**record_to_be_added)
    db.add(new_players)
    db.commit()
    db.refresh(new_players)
    players_inserted_record = new_players.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"players_inserted_record": players_inserted_record},
    }
    return res


async def put_players_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPlayersId,
):
    id: Union[int, float] = raw_data.id
    team_id: Union[int, float] = raw_data.team_id
    full_name: str = raw_data.full_name
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Players)
    query = query.filter(and_(models.Players.id == id))
    players_edited_record = query.first()

    if players_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "team_id": team_id,
            "full_name": full_name,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(players_edited_record, key, value)

        db.commit()

        db.refresh(players_edited_record)

        players_edited_record = (
            players_edited_record.to_dict()
            if hasattr(players_edited_record, "to_dict")
            else vars(players_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"players_edited_record": players_edited_record},
    }
    return res


async def delete_players_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Players)
    query = query.filter(and_(models.Players.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        players_deleted = record_to_delete.to_dict()
    else:
        players_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"players_deleted": players_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_me(request: Request, db: Session):

    # get auth header

    try:
        auth_header = request.headers.get("authorization").replace("Bearer ", "")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """oO8nmAUyXijmNMFZOGteIysZpudk89LuVWcNtP8H6hE=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    # profile_data = user_profile["data"]

    try:
        profile_data = user_profile["data"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"user_profile": profile_data},
    }
    return res


async def get_matches(request: Request, db: Session):

    query = db.query(models.Matches)

    matches_all = query.all()
    matches_all = (
        [new_data.to_dict() for new_data in matches_all] if matches_all else matches_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"matches_all": matches_all},
    }
    return res


async def get_matches_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Matches)
    query = query.filter(and_(models.Matches.id == id))

    matches_one = query.first()

    matches_one = (
        (
            matches_one.to_dict()
            if hasattr(matches_one, "to_dict")
            else vars(matches_one)
        )
        if matches_one
        else matches_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"matches_one": matches_one},
    }
    return res


async def post_matches(
    request: Request,
    db: Session,
    raw_data: schemas.PostMatches,
):
    team_home_id: Union[int, float] = raw_data.team_home_id
    team_away_id: Union[int, float] = raw_data.team_away_id
    format: str = raw_data.format
    match_date_dt: str = convert_to_datetime(raw_data.match_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "format": format,
        "team_away_id": team_away_id,
        "team_home_id": team_home_id,
        "created_at_dt": created_at_dt,
        "match_date_dt": match_date_dt,
    }
    new_matches = models.Matches(**record_to_be_added)
    db.add(new_matches)
    db.commit()
    db.refresh(new_matches)
    matches_inserted_record = new_matches.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"matches_inserted_record": matches_inserted_record},
    }
    return res


async def put_matches_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMatchesId,
):
    id: Union[int, float] = raw_data.id
    team_home_id: Union[int, float] = raw_data.team_home_id
    team_away_id: Union[int, float] = raw_data.team_away_id
    format: str = raw_data.format
    match_date_dt: str = convert_to_datetime(raw_data.match_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Matches)
    query = query.filter(and_(models.Matches.id == id))
    matches_edited_record = query.first()

    if matches_edited_record:
        for key, value in {
            "id": id,
            "format": format,
            "team_away_id": team_away_id,
            "team_home_id": team_home_id,
            "created_at_dt": created_at_dt,
            "match_date_dt": match_date_dt,
        }.items():
            setattr(matches_edited_record, key, value)

        db.commit()

        db.refresh(matches_edited_record)

        matches_edited_record = (
            matches_edited_record.to_dict()
            if hasattr(matches_edited_record, "to_dict")
            else vars(matches_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"matches_edited_record": matches_edited_record},
    }
    return res


async def delete_matches_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Matches)
    query = query.filter(and_(models.Matches.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        matches_deleted = record_to_delete.to_dict()
    else:
        matches_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"matches_deleted": matches_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJzaGVpa2hzaGFiZWVyMjM4QGdtYWlsLmNvbSIsICJ1c2VyX2lkIjogImY0MjgwMjU0YTkyZDQ3ZTY5MDU0YTZlZmZhOTZmZTNmIiwgIm9yZ19pZCI6ICJOQSIsICJzdGF0ZSI6ICJzaWdudXAiLCAicm9sZV9uYW1lIjogIk5BIiwgInJvbGVfaWQiOiAiTkEiLCAicGxhbl9pZCI6ICIxMTQiLCAiYWNjb3VudF92ZXJpZmllZCI6ICIxIiwgImFjY291bnRfc3RhdHVzIjogIjAiLCAidXNlcl9uYW1lIjogImY0MjgwMjU0YTkyZDQ3ZTY5MDU0YTZlZmZhOTZmZTNmIiwgInNpZ251cF9xdWVzdGlvbiI6IDAsICJ0b2tlbl9saW1pdCI6IG51bGwsICJ0b2tlbl90eXBlIjogImFjY2VzcyIsICJleHAiOiAxNzc4NjE3MzI5LCAiZXhwaXJ5X3RpbWUiOiAxNzc4NjE3MzI5fabom8EZBWOSX9jkVRQzUoVALox1dspUdCXMIDz85rYRS6DokqXkh2-gIBzWWb1mexsLt3UnIhHGh-QX3diBvAA",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_d1a64acc9d75467ea9cac0d006b29656",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """oO8nmAUyXijmNMFZOGteIysZpudk89LuVWcNtP8H6hE="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """oO8nmAUyXijmNMFZOGteIysZpudk89LuVWcNtP8H6hE="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res

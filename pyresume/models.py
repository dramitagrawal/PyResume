"""Pydantic models for a structured resume."""

from __future__ import annotations

from typing import List, Optional
from pydantic import BaseModel, Field, HttpUrl


class Location(BaseModel):
    city: str = ""
    region: str = ""
    country: str = ""


class Profile(BaseModel):
    network: str
    url: str = ""


class Basics(BaseModel):
    name: str
    label: str = ""
    email: str = ""
    phone: str = ""
    url: str = ""
    summary: str = ""
    location: Location = Field(default_factory=Location)
    profiles: List[Profile] = Field(default_factory=list)


class Experience(BaseModel):
    organization: str
    position: str
    start_date: str = ""
    end_date: str = "Present"
    summary: str = ""
    highlights: List[str] = Field(default_factory=list)


class Education(BaseModel):
    institution: str
    area: str = ""
    study_type: str = ""
    start_date: str = ""
    end_date: str = ""
    score: str = ""
    courses: List[str] = Field(default_factory=list)


class Skill(BaseModel):
    name: str
    level: str = ""
    keywords: List[str] = Field(default_factory=list)


class Project(BaseModel):
    name: str
    description: str = ""
    highlights: List[str] = Field(default_factory=list)
    keywords: List[str] = Field(default_factory=list)
    url: str = ""
    start_date: str = ""
    end_date: str = ""


class Publication(BaseModel):
    title: str
    publisher: str = ""
    release_date: str = ""
    url: str = ""
    summary: str = ""


class Award(BaseModel):
    title: str
    date: str = ""
    awarder: str = ""
    summary: str = ""


class Certificate(BaseModel):
    name: str
    date: str = ""
    issuer: str = ""
    url: str = ""
    file: str = ""  # relative path inside DocStore


class Language(BaseModel):
    language: str
    fluency: str = ""


class Interest(BaseModel):
    name: str
    keywords: List[str] = Field(default_factory=list)


class Resume(BaseModel):
    """Complete resume document."""
    basics: Basics
    experience: List[Experience] = Field(default_factory=list)
    education: List[Education] = Field(default_factory=list)
    skills: List[Skill] = Field(default_factory=list)
    projects: List[Project] = Field(default_factory=list)
    publications: List[Publication] = Field(default_factory=list)
    awards: List[Award] = Field(default_factory=list)
    certificates: List[Certificate] = Field(default_factory=list)
    languages: List[Language] = Field(default_factory=list)
    interests: List[Interest] = Field(default_factory=list)

    model_config = {"extra": "ignore"}

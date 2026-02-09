# Research: Database Models for Users and Todos

## Overview
This document captures research findings for implementing database models for users and todos using SQLModel and Neon PostgreSQL. The research addresses technical decisions and best practices for the chosen technologies.

## Decision: SQLModel as ORM
**Rationale**: SQLModel is the ideal choice for this project as it combines the power of SQLAlchemy with the usability of Pydantic. It provides type hints, validation, and seamless integration with FastAPI which is specified in the constitution.
**Alternatives considered**:
- Pure SQLAlchemy: More verbose, less integration with Pydantic
- Tortoise ORM: Async-first but less mature than SQLAlchemy-based solutions
- Peewee: Simpler but lacks advanced features needed for this project

## Decision: Neon PostgreSQL for Database
**Rationale**: Neon is a modern serverless PostgreSQL platform that perfectly matches the project's requirements for scalability and ease of use. It's specifically mentioned in the constitution as the required database technology.
**Alternatives considered**:
- Traditional PostgreSQL: Requires more infrastructure management
- SQLite: Insufficient for multi-user application requirements
- MongoDB: Doesn't fit well with relational data model required

## Decision: Automatic Timestamp Handling
**Rationale**: Using SQLModel's field with default factory functions to automatically set created_at and updated_at timestamps. This ensures consistency and reduces application-level logic.
**Implementation approach**: Using `Field(default_factory=datetime.utcnow)` for created_at and implementing a trigger or application-level logic for updated_at.

## Decision: Foreign Key Relationships
**Rationale**: Properly defining foreign key relationships between User and Todo models to ensure data integrity and enable efficient querying.
**Implementation approach**: Using SQLModel's Relationship functionality to define the connection between User and Todo models.

## Decision: Enum Usage for Priority and Status
**Rationale**: Using Python enums for priority and status fields to ensure data consistency and prevent invalid values from being stored.
**Implementation approach**: Defining PriorityEnum and StatusEnum classes that inherit from str and Enum to work properly with Pydantic/SQLModel.

## Decision: Password Hashing Implementation
**Rationale**: Using bcrypt through passlib for secure password hashing as recommended in the security-first principle of the constitution.
**Implementation approach**: Using passlib's CryptContext for password hashing with bcrypt scheme.

## Decision: Environment Variable Configuration
**Rationale**: Using Pydantic's BaseSettings to manage configuration through environment variables, specifically DATABASE_URL for Neon PostgreSQL connection.
**Implementation approach**: Creating a Settings class that loads from environment variables with appropriate defaults.

## Decision: Database Connection Management
**Rationale**: Implementing a proper database session management system to ensure efficient connection pooling and proper cleanup.
**Implementation approach**: Using SQLModel's Session with dependency injection in FastAPI for automatic session management.
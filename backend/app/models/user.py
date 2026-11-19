from sqlalchemy import Column, String, Integer, Boolean, ForeignKey, Enum as SQLEnum
from sqlalchemy.orm import relationship
import enum
from backend.app.core.database import Base
from backend.app.models.base import TimestampMixin, UUIDPrimaryKeyMixin

class PlanTier(str, enum.Enum):
    FREE = "free"
    STARTER = "starter"
    CREATOR = "creator"
    AGENCY = "agency"

class UserRole(str, enum.Enum):
    OWNER = "owner"
    ADMIN = "admin"
    EDITOR = "editor"
    VIEWER = "viewer"

class User(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "users"

    clerk_id = Column(String(128), unique=True, index=True, nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    full_name = Column(String(255), nullable=True)
    avatar_url = Column(String(512), nullable=True)

    # Relationships
    teams = relationship("TeamMember", back_populates="user", cascade="all, delete-orphan")
    videos = relationship("Video", back_populates="user", cascade="all, delete-orphan")
    subscriptions = relationship("Subscription", back_populates="user", uselist=False)

class Team(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "teams"

    name = Column(String(255), nullable=False)
    slug = Column(String(100), unique=True, index=True, nullable=False)
    owner_id = Column(String(36), ForeignKey("users.id"), nullable=False)

    members = relationship("TeamMember", back_populates="team", cascade="all, delete-orphan")
    videos = relationship("Video", back_populates="team")

class TeamMember(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "team_members"

    team_id = Column(String(36), ForeignKey("teams.id"), nullable=False)
    user_id = Column(String(36), ForeignKey("users.id"), nullable=False)
    role = Column(SQLEnum(UserRole), default=UserRole.MEMBER if hasattr(UserRole, 'MEMBER') else UserRole.EDITOR, nullable=False)

    team = relationship("Team", back_populates="members")
    user = relationship("User", back_populates="teams")

class Subscription(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "subscriptions"

    user_id = Column(String(36), ForeignKey("users.id"), unique=True, nullable=False)
    plan_tier = Column(SQLEnum(PlanTier), default=PlanTier.FREE, nullable=False)
    stripe_customer_id = Column(String(100), nullable=True)
    stripe_subscription_id = Column(String(100), nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)
    videos_processed_this_month = Column(Integer, default=0, nullable=False)
    monthly_video_limit = Column(Integer, default=3, nullable=False) # Free: 3, Starter: 30, Creator: 100, Agency: Unlimited

    user = relationship("User", back_populates="subscriptions")

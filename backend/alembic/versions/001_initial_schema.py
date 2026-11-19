"""initial schema

Revision ID: 001_initial_schema
Revises: 
Create Date: 2026-11-19 12:00:00.000000

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision = '001_initial_schema'
down_revision = None
branch_labels = None
depends_on = None

def upgrade() -> None:
    # Users table
    op.create_table(
        'users',
        sa.Column('id', sa.String(length=36), primary_key=True),
        sa.Column('clerk_id', sa.String(length=128), nullable=False, unique=True),
        sa.Column('email', sa.String(length=255), nullable=False, unique=True),
        sa.Column('full_name', sa.String(length=255), nullable=True),
        sa.Column('avatar_url', sa.String(length=512), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
    )

    # Teams table
    op.create_table(
        'teams',
        sa.Column('id', sa.String(length=36), primary_key=True),
        sa.Column('name', sa.String(length=255), nullable=False),
        sa.Column('slug', sa.String(length=100), nullable=False, unique=True),
        sa.Column('owner_id', sa.String(length=36), sa.ForeignKey('users.id'), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
    )

    # Team Members table
    op.create_table(
        'team_members',
        sa.Column('id', sa.String(length=36), primary_key=True),
        sa.Column('team_id', sa.String(length=36), sa.ForeignKey('teams.id'), nullable=False),
        sa.Column('user_id', sa.String(length=36), sa.ForeignKey('users.id'), nullable=False),
        sa.Column('role', sa.String(length=32), nullable=False, server_default='editor'),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
    )

    # Subscriptions table
    op.create_table(
        'subscriptions',
        sa.Column('id', sa.String(length=36), primary_key=True),
        sa.Column('user_id', sa.String(length=36), sa.ForeignKey('users.id'), unique=True, nullable=False),
        sa.Column('plan_tier', sa.String(length=32), nullable=False, server_default='free'),
        sa.Column('stripe_customer_id', sa.String(length=100), nullable=True),
        sa.Column('stripe_subscription_id', sa.String(length=100), nullable=True),
        sa.Column('is_active', sa.Boolean(), nullable=False, server_default='true'),
        sa.Column('videos_processed_this_month', sa.Integer(), nullable=False, server_default='0'),
        sa.Column('monthly_video_limit', sa.Integer(), nullable=False, server_default='3'),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
    )

    # Videos table
    op.create_table(
        'videos',
        sa.Column('id', sa.String(length=36), primary_key=True),
        sa.Column('user_id', sa.String(length=36), sa.ForeignKey('users.id'), nullable=False),
        sa.Column('team_id', sa.String(length=36), sa.ForeignKey('teams.id'), nullable=True),
        sa.Column('source_url', sa.String(length=1024), nullable=False),
        sa.Column('youtube_id', sa.String(length=64), nullable=True),
        sa.Column('title', sa.String(length=500), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('channel_name', sa.String(length=255), nullable=True),
        sa.Column('thumbnail_url', sa.String(length=1024), nullable=True),
        sa.Column('duration_seconds', sa.Float(), nullable=False, server_default='0.0'),
        sa.Column('raw_video_path', sa.String(length=1024), nullable=True),
        sa.Column('audio_path', sa.String(length=1024), nullable=True),
        sa.Column('storage_key', sa.String(length=512), nullable=True),
        sa.Column('detected_language', sa.String(length=32), nullable=False, server_default='en'),
        sa.Column('transcript_json', postgresql.JSON(astext_type=sa.Text()), nullable=True),
        sa.Column('audio_features_json', postgresql.JSON(astext_type=sa.Text()), nullable=True),
        sa.Column('visual_features_json', postgresql.JSON(astext_type=sa.Text()), nullable=True),
        sa.Column('sponsor_segments_json', postgresql.JSON(astext_type=sa.Text()), nullable=True),
        sa.Column('status', sa.String(length=32), nullable=False, server_default='pending'),
        sa.Column('progress_percentage', sa.Integer(), nullable=False, server_default='0'),
        sa.Column('error_message', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
    )

    # Clips table
    op.create_table(
        'clips',
        sa.Column('id', sa.String(length=36), primary_key=True),
        sa.Column('video_id', sa.String(length=36), sa.ForeignKey('videos.id'), nullable=False),
        sa.Column('start_time', sa.Float(), nullable=False),
        sa.Column('end_time', sa.Float(), nullable=False),
        sa.Column('duration', sa.Float(), nullable=False),
        sa.Column('viral_score', sa.Float(), nullable=False),
        sa.Column('score_breakdown', postgresql.JSON(astext_type=sa.Text()), nullable=False),
        sa.Column('hook_start', sa.Float(), nullable=True),
        sa.Column('hook_end', sa.Float(), nullable=True),
        sa.Column('main_value_start', sa.Float(), nullable=True),
        sa.Column('main_value_end', sa.Float(), nullable=True),
        sa.Column('cta_start', sa.Float(), nullable=True),
        sa.Column('cta_end', sa.Float(), nullable=True),
        sa.Column('viral_reasoning', sa.Text(), nullable=True),
        sa.Column('key_lesson', sa.Text(), nullable=True),
        sa.Column('emotional_statement', sa.Text(), nullable=True),
        sa.Column('surprising_fact', sa.Text(), nullable=True),
        sa.Column('aspect_ratio', sa.String(length=16), nullable=False, server_default='9:16'),
        sa.Column('tracking_keyframes', postgresql.JSON(astext_type=sa.Text()), nullable=True),
        sa.Column('subtitle_style', sa.String(length=32), nullable=False, server_default='hormozi'),
        sa.Column('subtitle_language', sa.String(length=32), nullable=False, server_default='en'),
        sa.Column('subtitle_words', postgresql.JSON(astext_type=sa.Text()), nullable=True),
        sa.Column('ass_subtitle_url', sa.String(length=1024), nullable=True),
        sa.Column('original_hook', sa.Text(), nullable=True),
        sa.Column('hook_variations', postgresql.JSON(astext_type=sa.Text()), nullable=True),
        sa.Column('selected_hook_index', sa.Integer(), nullable=False, server_default='0'),
        sa.Column('content_optimizations', postgresql.JSON(astext_type=sa.Text()), nullable=True),
        sa.Column('b_roll_cues', postgresql.JSON(astext_type=sa.Text()), nullable=True),
        sa.Column('status', sa.String(length=32), nullable=False, server_default='detected'),
        sa.Column('preview_video_url', sa.String(length=1024), nullable=True),
        sa.Column('final_video_url', sa.String(length=1024), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
    )

    # Export Jobs table
    op.create_table(
        'export_jobs',
        sa.Column('id', sa.String(length=36), primary_key=True),
        sa.Column('clip_id', sa.String(length=36), sa.ForeignKey('clips.id'), nullable=False),
        sa.Column('user_id', sa.String(length=36), sa.ForeignKey('users.id'), nullable=False),
        sa.Column('resolution_width', sa.Integer(), nullable=False, server_default='1080'),
        sa.Column('resolution_height', sa.Integer(), nullable=False, server_default='1920'),
        sa.Column('fps', sa.Integer(), nullable=False, server_default='60'),
        sa.Column('file_format', sa.String(length=16), nullable=False, server_default='mp4'),
        sa.Column('status', sa.String(length=32), nullable=False, server_default='queued'),
        sa.Column('progress_percentage', sa.Integer(), nullable=False, server_default='0'),
        sa.Column('output_s3_url', sa.String(length=1024), nullable=True),
        sa.Column('file_size_bytes', sa.Integer(), nullable=False, server_default='0'),
        sa.Column('render_duration_seconds', sa.Float(), nullable=False, server_default='0.0'),
        sa.Column('error_log', sa.String(length=2048), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
    )

def downgrade() -> None:
    op.drop_table('export_jobs')
    op.drop_table('clips')
    op.drop_table('videos')
    op.drop_table('subscriptions')
    op.drop_table('team_members')
    op.drop_table('teams')
    op.drop_table('users')

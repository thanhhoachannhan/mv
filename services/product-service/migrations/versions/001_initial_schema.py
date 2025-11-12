"""Initial schema for Product Service.

Revision ID: 001
Revises: 
Create Date: 2025-11-12
"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import UUID, JSONB

revision = '001'
down_revision = None

def upgrade() -> None:
    # Create categories table
    op.create_table(
        'categories',
        sa.Column('id', UUID(as_uuid=True), primary_key=True),
        sa.Column('name', sa.String(255), nullable=False),
        sa.Column('slug', sa.String(255), unique=True, nullable=False),
        sa.Column('description', sa.Text),
        sa.Column('parent_id', UUID(as_uuid=True), sa.ForeignKey('categories.id', ondelete='SET NULL')),
        sa.Column('created_at', sa.DateTime(), nullable=False, server_default=sa.text('NOW()')),
        sa.Column('updated_at', sa.DateTime(), nullable=False, server_default=sa.text('NOW()')),
    )
    op.create_index('idx_categories_slug', 'categories', ['slug'])

    # Create products table
    op.create_table(
        'products',
        sa.Column('id', UUID(as_uuid=True), primary_key=True),
        sa.Column('vendor_id', UUID(as_uuid=True), nullable=False),
        sa.Column('category_id', UUID(as_uuid=True), sa.ForeignKey('categories.id', ondelete='SET NULL')),
        sa.Column('name', sa.String(255), nullable=False),
        sa.Column('slug', sa.String(255), unique=True, nullable=False),
        sa.Column('description', sa.Text),
        sa.Column('price', sa.Float(), nullable=False),
        sa.Column('compare_price', sa.Float()),
        sa.Column('cost_per_item', sa.Float()),
        sa.Column('sku', sa.String(100), unique=True),
        sa.Column('barcode', sa.String(100)),
        sa.Column('quantity', sa.Integer(), nullable=False, server_default='0'),
        sa.Column('track_quantity', sa.Boolean(), server_default='true'),
        sa.Column('is_active', sa.Boolean(), server_default='true'),
        sa.Column('weight', sa.Float()),
        sa.Column('dimensions', JSONB),
        sa.Column('created_at', sa.DateTime(), nullable=False, server_default=sa.text('NOW()')),
        sa.Column('updated_at', sa.DateTime(), nullable=False, server_default=sa.text('NOW()')),
    )
    op.create_index('idx_products_vendor_id', 'products', ['vendor_id'])
    op.create_index('idx_products_slug', 'products', ['slug'])
    op.create_index('idx_products_sku', 'products', ['sku'])

    # Create product_images table
    op.create_table(
        'product_images',
        sa.Column('id', UUID(as_uuid=True), primary_key=True),
        sa.Column('product_id', UUID(as_uuid=True), sa.ForeignKey('products.id', ondelete='CASCADE'), nullable=False),
        sa.Column('url', sa.Text(), nullable=False),
        sa.Column('alt_text', sa.String(255)),
        sa.Column('position', sa.Integer(), server_default='0'),
        sa.Column('created_at', sa.DateTime(), nullable=False, server_default=sa.text('NOW()')),
    )
    op.create_index('idx_product_images_product_id', 'product_images', ['product_id'])

def downgrade() -> None:
    op.drop_table('product_images')
    op.drop_table('products')
    op.drop_table('categories')


#!/usr/bin/env python3
"""Seed test data to database."""
import asyncio
import sys
from pathlib import Path

# Add services to path
sys.path.insert(0, str(Path(__file__).parent.parent / "services" / "user-service"))
sys.path.insert(0, str(Path(__file__).parent.parent / "services" / "product-service"))
sys.path.insert(0, str(Path(__file__).parent.parent / "services" / "order-service"))


async def seed_users():
    """Seed test users."""
    print("🌱 Seeding users...")
    # TODO: Implement after User Service is created
    print("✓ Users seeded (placeholder)")


async def seed_products():
    """Seed test products."""
    print("🌱 Seeding products...")
    # TODO: Implement after Product Service is created
    print("✓ Products seeded (placeholder)")


async def seed_orders():
    """Seed test orders."""
    print("🌱 Seeding orders...")
    # TODO: Implement after Order Service is created
    print("✓ Orders seeded (placeholder)")


async def main():
    """Main seed function."""
    print("=" * 50)
    print("Seeding Test Data")
    print("=" * 50)
    print()
    
    try:
        await seed_users()
        await seed_products()
        await seed_orders()
        
        print()
        print("=" * 50)
        print("✓ All data seeded successfully!")
        print("=" * 50)
        
    except Exception as e:
        print(f"❌ Error seeding data: {e}")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())


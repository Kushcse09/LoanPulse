"""
Seed Data Script for LoanPulse Desk Demo
"""

import sys
import os
from datetime import date, datetime, timedelta
from decimal import Decimal

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database import SessionLocal, init_db
from app.models.user import User, UserRole
from app.models.loan import Loan, LoanStatus
from app.models.obligation import Obligation, ObligationType, ObligationStatus, Frequency, RiskLevel
from app.models.covenant_metric import CovenantMetric
from app.models.alert import Alert, AlertType
from app.services.user_service import pwd_context


def seed_database():
    """Seed the database with demo data."""
    print("🌱 Seeding database...")
    
    # Initialize database
    init_db()
    
    db = SessionLocal()
    
    try:
        # Check if data already exists
        if db.query(User).first():
            print("⚠️  Database already contains data. Skipping seed.")
            return
        
        # Create users
        print("👤 Creating users...")
        users = [
            User(
                name="Admin User",
                email="admin@loanpulse.com",
                password_hash=pwd_context.hash("admin123"),
                role=UserRole.ADMIN,
                organization="LoanPulse Corp"
            ),
            User(
                name="John Compliance",
                email="john@loanpulse.com",
                password_hash=pwd_context.hash("password123"),
                role=UserRole.COMPLIANCE_OFFICER,
                organization="LoanPulse Corp"
            ),
            User(
                name="Sarah Analyst",
                email="sarah@loanpulse.com",
                password_hash=pwd_context.hash("password123"),
                role=UserRole.ANALYST,
                organization="LoanPulse Corp"
            ),
        ]
        
        for user in users:
            db.add(user)
        db.commit()
        
        admin = users[0]
        
        # Create loans
        print("💰 Creating loans...")
        loans = [
            Loan(
                borrower="Acme Corporation",
                lender="First National Bank",
                currency="USD",
                amount=Decimal("5000000.00"),
                start_date=date(2024, 1, 15),
                maturity_date=date(2027, 1, 15),
                status=LoanStatus.ACTIVE,
                created_by=admin.id
            ),
            Loan(
                borrower="TechStart Inc",
                lender="Silicon Valley Bank",
                currency="USD",
                amount=Decimal("2500000.00"),
                start_date=date(2024, 6, 1),
                maturity_date=date(2029, 6, 1),
                status=LoanStatus.ACTIVE,
                created_by=admin.id
            ),
            Loan(
                borrower="Global Logistics Ltd",
                lender="International Finance Corp",
                currency="EUR",
                amount=Decimal("10000000.00"),
                start_date=date(2023, 3, 1),
                maturity_date=date(2028, 3, 1),
                status=LoanStatus.ACTIVE,
                created_by=admin.id
            ),
        ]
        
        for loan in loans:
            db.add(loan)
        db.commit()
        
        # Create obligations
        print("📋 Creating obligations...")
        today = date.today()
        
        obligations = [
            # Acme Corporation obligations
            Obligation(
                loan_id=loans[0].id,
                type=ObligationType.COVENANT,
                description="Maintain minimum debt service coverage ratio of 1.25x",
                due_date=today + timedelta(days=30),
                frequency=Frequency.QUARTERLY,
                status=ObligationStatus.PENDING,
                risk_level=RiskLevel.HIGH
            ),
            Obligation(
                loan_id=loans[0].id,
                type=ObligationType.REPORTING,
                description="Submit quarterly financial statements",
                due_date=today + timedelta(days=15),
                frequency=Frequency.QUARTERLY,
                status=ObligationStatus.PENDING,
                risk_level=RiskLevel.MEDIUM
            ),
            Obligation(
                loan_id=loans[0].id,
                type=ObligationType.ESG,
                description="Annual sustainability report submission",
                due_date=today + timedelta(days=60),
                frequency=Frequency.ANNUAL,
                status=ObligationStatus.PENDING,
                risk_level=RiskLevel.LOW
            ),
            # TechStart obligations
            Obligation(
                loan_id=loans[1].id,
                type=ObligationType.COVENANT,
                description="Maintain minimum cash balance of $500,000",
                due_date=today + timedelta(days=7),
                frequency=Frequency.MONTHLY,
                status=ObligationStatus.PENDING,
                risk_level=RiskLevel.CRITICAL
            ),
            Obligation(
                loan_id=loans[1].id,
                type=ObligationType.PAYMENT,
                description="Monthly interest payment",
                due_date=today + timedelta(days=5),
                frequency=Frequency.MONTHLY,
                status=ObligationStatus.PENDING,
                risk_level=RiskLevel.HIGH
            ),
            # Global Logistics obligations
            Obligation(
                loan_id=loans[2].id,
                type=ObligationType.COVENANT,
                description="Maximum leverage ratio of 3.5x EBITDA",
                due_date=today - timedelta(days=5),
                frequency=Frequency.QUARTERLY,
                status=ObligationStatus.COMPLIANT,
                risk_level=RiskLevel.HIGH
            ),
            Obligation(
                loan_id=loans[2].id,
                type=ObligationType.EVENT,
                description="Notify lender of any material litigation",
                due_date=today + timedelta(days=90),
                frequency=Frequency.ONE_TIME,
                status=ObligationStatus.PENDING,
                risk_level=RiskLevel.MEDIUM
            ),
        ]
        
        for obligation in obligations:
            db.add(obligation)
        db.commit()
        
        # Create covenant metrics
        print("📊 Creating covenant metrics...")
        metrics = [
            CovenantMetric(
                obligation_id=obligations[0].id,
                metric_name="Debt Service Coverage Ratio",
                threshold=Decimal("1.25"),
                current_value=Decimal("1.42")
            ),
            CovenantMetric(
                obligation_id=obligations[3].id,
                metric_name="Minimum Cash Balance",
                threshold=Decimal("500000"),
                current_value=Decimal("650000")
            ),
            CovenantMetric(
                obligation_id=obligations[5].id,
                metric_name="Leverage Ratio",
                threshold=Decimal("3.50"),
                current_value=Decimal("2.80")
            ),
        ]
        
        for metric in metrics:
            db.add(metric)
        db.commit()
        
        # Create alerts
        print("🔔 Creating alerts...")
        alerts = [
            Alert(
                obligation_id=obligations[1].id,
                trigger_date=datetime.now() + timedelta(days=7),
                alert_type=AlertType.DEADLINE_APPROACHING,
                sent_status=False
            ),
            Alert(
                obligation_id=obligations[3].id,
                trigger_date=datetime.now(),
                alert_type=AlertType.DEADLINE_APPROACHING,
                sent_status=False
            ),
            Alert(
                obligation_id=obligations[4].id,
                trigger_date=datetime.now() - timedelta(days=1),
                alert_type=AlertType.DEADLINE_APPROACHING,
                sent_status=True,
                sent_at=datetime.now() - timedelta(days=1)
            ),
        ]
        
        for alert in alerts:
            db.add(alert)
        db.commit()
        
        print("✅ Database seeded successfully!")
        print(f"   - {len(users)} users created")
        print(f"   - {len(loans)} loans created")
        print(f"   - {len(obligations)} obligations created")
        print(f"   - {len(metrics)} covenant metrics created")
        print(f"   - {len(alerts)} alerts created")
        print("\n📧 Demo credentials:")
        print("   Admin: admin@loanpulse.com / admin123")
        print("   Officer: john@loanpulse.com / password123")
        print("   Analyst: sarah@loanpulse.com / password123")
        
    except Exception as e:
        print(f"❌ Error seeding database: {e}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()

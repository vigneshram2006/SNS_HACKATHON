from sqlalchemy.orm import Session
import models, schemas
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")

def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = pwd_context.hash(user.password)
    db_user = models.User(email=user.email, name=user.name, password_hash=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def get_transactions(db: Session, user_id: int, skip: int = 0, limit: int = 100):
    return db.query(models.Transaction).filter(models.Transaction.owner_id == user_id).offset(skip).limit(limit).all()

def create_user_transaction(db: Session, transaction: schemas.TransactionCreate, user_id: int):
    db_transaction = models.Transaction(**transaction.dict(), owner_id=user_id)
    db.add(db_transaction)
    db.commit()
    db.refresh(db_transaction)
    return db_transaction

def get_reports(db: Session, user_id: int, limit: int = 5):
    return db.query(models.Report).filter(models.Report.owner_id == user_id).order_by(models.Report.created_at.desc()).limit(limit).all()

def create_report(db: Session, report: schemas.ReportBase, user_id: int):
    db_report = models.Report(**report.dict(), owner_id=user_id)
    db.add(db_report)
    db.commit()
    db.refresh(db_report)
    return db_report

def get_receivables(db: Session, user_id: int, skip: int = 0, limit: int = 100):
    return db.query(models.Receivable).filter(models.Receivable.owner_id == user_id).offset(skip).limit(limit).all()

def create_receivable(db: Session, receivable: schemas.ReceivableBase, user_id: int):
    db_receivable = models.Receivable(**receivable.dict(), owner_id=user_id)
    db.add(db_receivable)
    db.commit()
    db.refresh(db_receivable)
    return db_receivable

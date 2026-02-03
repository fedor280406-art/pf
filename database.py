"""
Модели базы данных для хранения результатов анализа
"""

from sqlalchemy import create_engine, Column, Integer, String, Float, Text, JSON, DateTime, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import json

Base = declarative_base()

class SessionRecord(Base):
    """Модель для хранения записей сессий"""
    __tablename__ = 'session_records'
    
    id = Column(Integer, primary_key=True)
    session_id = Column(String(100), unique=True)
    url = Column(String(500))
    timestamp = Column(DateTime, default=datetime.utcnow)
    duration = Column(Float)  # Длительность в секундах
    scroll_depth = Column(Float)  # Глубина скролла в процентах
    clicks_count = Column(Integer)
    pages_viewed = Column(Integer)
    behavior_pattern = Column(String(50))
    behavior_score = Column(Float)
    quantum_hash = Column(String(256))
    raw_data = Column(JSON)  # Исходные данные
    analysis_result = Column(JSON)  # Результаты анализа
    
    def __repr__(self):
        return f"<SessionRecord(session_id='{self.session_id}', score={self.behavior_score})>"

class WebsiteReport(Base):
    """Модель для хранения отчётов по сайтам"""
    __tablename__ = 'website_reports'
    
    id = Column(Integer, primary_key=True)
    report_id = Column(String(100), unique=True)
    url = Column(String(500))
    generated_at = Column(DateTime, default=datetime.utcnow)
    total_sessions = Column(Integer)
    avg_behavior_score = Column(Float)
    site_rating = Column(String(100))
    suspicious_activity = Column(Boolean, default=False)
    recommendations = Column(JSON)
    full_report = Column(JSON)
    
    def __repr__(self):
        return f"<WebsiteReport(report_id='{self.report_id}', rating='{self.site_rating}')>"

class AnomalyDetection(Base):
    """Модель для хранения обнаруженных аномалий"""
    __tablename__ = 'anomaly_detections'
    
    id = Column(Integer, primary_key=True)
    session_id = Column(String(100))
    anomaly_type = Column(String(100))
    anomaly_score = Column(Float)
    detected_at = Column(DateTime, default=datetime.utcnow)
    details = Column(JSON)
    
    def __repr__(self):
        return f"<AnomalyDetection(type='{self.anomaly_type}', score={self.anomaly_score})>"

# Создаём движок базы данных (SQLite для начала)
engine = create_engine('sqlite:///quantum_behavior.db', echo=False)

# Создаём таблицы
Base.metadata.create_all(engine)

# Создаём сессию
Session = sessionmaker(bind=engine)

def init_database():
    """Инициализация базы данных"""
    print("🗄️  База данных инициализирована: quantum_behavior.db")
    return engine

def save_session_record(session_data: dict):
    """Сохранение записи о сессии в базу данных"""
    db_session = Session()
    
    try:
        record = SessionRecord(
            session_id=session_data.get('session_id', f"session_{datetime.utcnow().timestamp()}"),
            url=session_data.get('url', ''),
            timestamp=datetime.fromisoformat(session_data.get('timestamp', datetime.utcnow().isoformat())),
            duration=session_data.get('duration', 0),
            scroll_depth=session_data.get('scroll_depth', 0),
            clicks_count=session_data.get('clicks_count', 0),
            pages_viewed=session_data.get('pages_viewed', 1),
            behavior_pattern=session_data.get('behavior_pattern', 'unknown'),
            behavior_score=session_data.get('behavior_score', 0),
            quantum_hash=session_data.get('quantum_hash', ''),
            raw_data=session_data.get('raw_data', {}),
            analysis_result=session_data.get('analysis_result', {})
        )
        
        db_session.add(record)
        db_session.commit()
        print(f"💾 Сессия сохранена в БД: {record.session_id}")
        return record.id
        
    except Exception as e:
        print(f"❌ Ошибка сохранения в БД: {e}")
        db_session.rollback()
        return None
        
    finally:
        db_session.close()

def save_website_report(report_data: dict):
    """Сохранение отчёта по сайту в базу данных"""
    db_session = Session()
    
    try:
        report = WebsiteReport(
            report_id=report_data.get('report_id', ''),
            url=report_data.get('url', ''),
            generated_at=datetime.fromisoformat(report_data.get('generated_at', datetime.utcnow().isoformat())),
            total_sessions=report_data.get('summary', {}).get('total_sessions_analyzed', 0),
            avg_behavior_score=report_data.get('summary', {}).get('average_behavior_score', 0),
            site_rating=report_data.get('summary', {}).get('site_rating', ''),
            suspicious_activity=report_data.get('summary', {}).get('suspicious_activity_detected', False),
            recommendations=report_data.get('recommendations', {}),
            full_report=report_data
        )
        
        db_session.add(report)
        db_session.commit()
        print(f"💾 Отчёт сохранён в БД: {report.report_id}")
        return report.id
        
    except Exception as e:
        print(f"❌ Ошибка сохранения отчёта в БД: {e}")
        db_session.rollback()
        return None
        
    finally:
        db_session.close()

def get_session_statistics(days: int = 7):
    """Получение статистики за последние N дней"""
    db_session = Session()
    
    try:
        from datetime import datetime, timedelta
        cutoff_date = datetime.utcnow() - timedelta(days=days)
        
        # Общая статистика
        total_sessions = db_session.query(SessionRecord).count()
        recent_sessions = db_session.query(SessionRecord).filter(
            SessionRecord.timestamp >= cutoff_date
        ).count()
        
        # Средние показатели
        avg_score = db_session.query(func.avg(SessionRecord.behavior_score)).scalar() or 0
        avg_duration = db_session.query(func.avg(SessionRecord.duration)).scalar() or 0
        
        # Распределение по паттернам
        from sqlalchemy import func
        pattern_distribution = db_session.query(
            SessionRecord.behavior_pattern,
            func.count(SessionRecord.id)
        ).group_by(SessionRecord.behavior_pattern).all()
        
        return {
            'total_sessions': total_sessions,
            'recent_sessions': recent_sessions,
            'avg_behavior_score': round(avg_score, 2),
            'avg_session_duration': round(avg_duration, 2),
            'pattern_distribution': dict(pattern_distribution)
        }
        
    finally:
        db_session.close()

def get_recent_reports(limit: int = 10):
    """Получение последних отчётов"""
    db_session = Session()
    
    try:
        reports = db_session.query(WebsiteReport).order_by(
            WebsiteReport.generated_at.desc()
        ).limit(limit).all()
        
        return [
            {
                'report_id': r.report_id,
                'url': r.url,
                'generated_at': r.generated_at.isoformat(),
                'site_rating': r.site_rating,
                'avg_score': r.avg_behavior_score,
                'sessions': r.total_sessions
            }
            for r in reports
        ]
        
    finally:
        db_session.close()

if __name__ == "__main__":
    # Тест базы данных
    init_database()
    print("✅ Модели базы данных созданы")
    
    # Тестовые данные
    test_session = {
        'session_id': f"test_session_{datetime.utcnow().timestamp()}",
        'url': 'http://test.com',
        'duration': 45.5,
        'scroll_depth': 78.3,
        'clicks_count': 6,
        'behavior_pattern': 'explorer',
        'behavior_score': 78.5,
        'quantum_hash': 'test_hash_123'
    }
    
    save_session_record(test_session)
    print("✅ Тест базы данных пройден")

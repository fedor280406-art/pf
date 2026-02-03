"""
Продвинутый анализатор поведенческих факторов
"""

import asyncio
import json
import hashlib
from datetime import datetime
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
import numpy as np

@dataclass
class BehaviorMetrics:
    url: str
    timestamp: str
    session_duration: float
    scroll_depth_percent: float
    clicks_count: int
    mouse_movements: int
    pages_viewed: int
    bounce: bool
    actions: List[str]
    quantum_hash: str

class AdvancedBehaviorAnalyzer:
    def __init__(self):
        self.sessions_data = []
        print("🧠 Advanced Behavior Analyzer инициализирован")
    
    def calculate_behavior_score(self, metrics: BehaviorMetrics) -> float:
        """Расчёт общего скора поведения"""
        scores = {
            'duration': min(metrics.session_duration / 60.0, 1.0),  # до 60 секунд
            'scroll': metrics.scroll_depth_percent / 100.0,
            'clicks': min(metrics.clicks_count / 10.0, 1.0),  # до 10 кликов
            'engagement': min(len(metrics.actions) / 20.0, 1.0),  # до 20 действий
            'pages': min(metrics.pages_viewed / 5.0, 1.0)  # до 5 страниц
        }
        
        # Веса для разных факторов
        weights = {
            'duration': 0.25,
            'scroll': 0.20,
            'clicks': 0.20,
            'engagement': 0.20,
            'pages': 0.15
        }
        
        total_score = sum(scores[factor] * weights[factor] for factor in scores)
        return round(total_score * 100, 2)
    
    def detect_anomalies(self, metrics: BehaviorMetrics) -> List[str]:
        """Детекция аномалий в поведении"""
        anomalies = []
        
        # Проверяем на бот-подобное поведение
        if metrics.session_duration < 2:
            anomalies.append("Слишком короткая сессия (<2 сек)")
        
        if metrics.scroll_depth_percent > 95 and metrics.session_duration < 5:
            anomalies.append("Подозрительно быстрый полный скролл")
        
        if metrics.clicks_count > 15 and metrics.session_duration < 10:
            anomalies.append("Слишком много кликов за короткое время")
        
        if metrics.bounce and metrics.session_duration > 30:
            anomalies.append("Долгий отказ (противоречивое поведение)")
        
        # Проверяем на человеческое поведение
        human_signs = []
        if 10 < metrics.session_duration < 300:
            human_signs.append("Нормальное время сессии")
        
        if 30 < metrics.scroll_depth_percent < 90:
            human_signs.append("Естественный скроллинг")
        
        if 2 <= metrics.clicks_count <= 8:
            human_signs.append("Умеренное количество кликов")
        
        return {
            'anomalies': anomalies,
            'human_signs': human_signs,
            'is_suspicious': len(anomalies) > 2
        }
    
    def generate_quantum_signature(self, metrics: BehaviorMetrics) -> Dict:
        """Генерация квантово-устойчивой подписи сессии"""
        data_string = f"{metrics.url}{metrics.timestamp}{metrics.session_duration}{metrics.scroll_depth_percent}"
        
        # Многократное хеширование для "квантовой устойчивости"
        hash1 = hashlib.shake_256(data_string.encode()).hexdigest(64)
        hash2 = hashlib.sha3_512(hash1.encode()).hexdigest()
        final_hash = hashlib.blake2b(hash2.encode()).hexdigest()
        
        return {
            'signature': final_hash,
            'algorithm': 'SHAKE256+SHA3-512+BLAKE2b',
            'timestamp': datetime.now().isoformat()
        }
    
    def analyze_session(self, raw_metrics: Dict) -> Dict:
        """Полный анализ сессии"""
        metrics = BehaviorMetrics(
            url=raw_metrics.get('url', ''),
            timestamp=raw_metrics.get('timestamp', ''),
            session_duration=raw_metrics.get('session_duration', 0),
            scroll_depth_percent=raw_metrics.get('scroll_depth_percent', 0),
            clicks_count=raw_metrics.get('clicks_count', 0),
            mouse_movements=raw_metrics.get('mouse_movements', 0),
            pages_viewed=raw_metrics.get('pages_viewed', 1),
            bounce=raw_metrics.get('bounce', True),
            actions=raw_metrics.get('actions', []),
            quantum_hash=raw_metrics.get('quantum_hash', '')
        )
        
        # Выполняем анализ
        behavior_score = self.calculate_behavior_score(metrics)
        anomaly_analysis = self.detect_anomalies(metrics)
        quantum_signature = self.generate_quantum_signature(metrics)
        
        # Определяем тип поведения
        if behavior_score < 30:
            behavior_type = "Отказ (Bounce)"
        elif behavior_score < 60:
            behavior_type = "Поверхностный просмотр"
        elif behavior_score < 80:
            behavior_type = "Активное взаимодействие"
        else:
            behavior_type = "Глубокое вовлечение"
        
        result = {
            'metrics': {
                'behavior_score': behavior_score,
                'behavior_type': behavior_type,
                'session_duration': metrics.session_duration,
                'scroll_depth': metrics.scroll_depth_percent,
                'clicks': metrics.clicks_count,
                'pages_viewed': metrics.pages_viewed
            },
            'analysis': anomaly_analysis,
            'quantum': quantum_signature,
            'recommendations': self.generate_recommendations(behavior_score, anomaly_analysis)
        }
        
        self.sessions_data.append(result)
        return result
    
    def generate_recommendations(self, score: float, anomaly_analysis: Dict) -> List[str]:
        """Генерация рекомендаций на основе анализа"""
        recommendations = []
        
        if score < 40:
            recommendations.append("Улучшить вовлеченность на странице")
            recommendations.append("Добавить интерактивные элементы")
        
        if anomaly_analysis['is_suspicious']:
            recommendations.append("Внимание: возможна накрутка поведения")
            recommendations.append("Рекомендуется дополнительная проверка сессии")
        
        if score > 70 and not anomaly_analysis['is_suspicious']:
            recommendations.append("Отличное пользовательское поведение")
            recommendations.append("Продолжать текущую стратегию")
        
        return recommendations
    
    def get_statistics(self) -> Dict:
        """Получение статистики по всем сессиям"""
        if not self.sessions_data:
            return {}
        
        scores = [s['metrics']['behavior_score'] for s in self.sessions_data]
        durations = [s['metrics']['session_duration'] for s in self.sessions_data]
        
        return {
            'total_sessions': len(self.sessions_data),
            'avg_behavior_score': np.mean(scores) if scores else 0,
            'avg_session_duration': np.mean(durations) if durations else 0,
            'suspicious_sessions': sum(1 for s in self.sessions_data if s['analysis']['is_suspicious']),
            'behavior_distribution': {
                'bounce': sum(1 for s in self.sessions_data if s['metrics']['behavior_score'] < 30),
                'casual': sum(1 for s in self.sessions_data if 30 <= s['metrics']['behavior_score'] < 60),
                'active': sum(1 for s in self.sessions_data if 60 <= s['metrics']['behavior_score'] < 80),
                'engaged': sum(1 for s in self.sessions_data if s['metrics']['behavior_score'] >= 80)
            }
        }

async def test_analyzer():
    """Тест анализатора"""
    analyzer = AdvancedBehaviorAnalyzer()
    
    # Тестовые данные разных типов поведения
    test_sessions = [
        {
            'url': 'http://localhost:8000',
            'timestamp': datetime.now().isoformat(),
            'session_duration': 3.5,
            'scroll_depth_percent': 15,
            'clicks_count': 0,
            'mouse_movements': 2,
            'pages_viewed': 1,
            'bounce': True,
            'actions': ['page_load', 'scroll_short'],
            'quantum_hash': 'test_hash_1'
        },
        {
            'url': 'http://localhost:8000',
            'timestamp': datetime.now().isoformat(),
            'session_duration': 45.2,
            'scroll_depth_percent': 78,
            'clicks_count': 5,
            'mouse_movements': 23,
            'pages_viewed': 3,
            'bounce': False,
            'actions': ['page_load', 'scroll', 'click_button', 'navigate', 'form_interaction'],
            'quantum_hash': 'test_hash_2'
        }
    ]
    
    print("🧪 Тестирование анализатора поведения...")
    
    for i, session in enumerate(test_sessions):
        print(f"\n📊 Анализ сессии {i + 1}:")
        result = analyzer.analyze_session(session)
        
        print(f"  Оценка поведения: {result['metrics']['behavior_score']}/100")
        print(f"  Тип: {result['metrics']['behavior_type']}")
        print(f"  Аномалии: {len(result['analysis']['anomalies'])}")
        print(f"  Подпись: {result['quantum']['signature'][:32]}...")
    
    stats = analyzer.get_statistics()
    print(f"\n📈 Статистика: {stats['total_sessions']} сессий, средняя оценка: {stats['avg_behavior_score']:.1f}")
    
    return analyzer

if __name__ == "__main__":
    asyncio.run(test_analyzer())

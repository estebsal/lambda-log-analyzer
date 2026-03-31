#!/usr/bin/env python3
"""
Log Analyzer Module
Analiza archivos de log y extrae métricas y patrones
Author: Esteban Torres Salazar
"""

import re
from datetime import datetime
from collections import defaultdict, Counter
from typing import Dict, List, Tuple


class LogAnalyzer:
    """Analizador de archivos de log"""

    def __init__(self):
        """Inicializa el analizador con patrones de regex"""

        # Patrones para detectar niveles de log
        self.log_pattern = re.compile(
            r'(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2})\s+'  # Timestamp
            r'(INFO|WARNING|ERROR|CRITICAL|DEBUG)\s+'      # Level
            r'(.+)'                                         # Message
        )

        # Patrones para detectar problemas específicos
        self.error_patterns = {
            'timeout': re.compile(r'timeout', re.IGNORECASE),
            'connection': re.compile(r'connection\s+(failed|refused|timeout)', re.IGNORECASE),
            'memory': re.compile(r'memory|out of memory|oom', re.IGNORECASE),
            'database': re.compile(r'database|db|sql', re.IGNORECASE),
            'api': re.compile(r'api|endpoint|gateway', re.IGNORECASE),
            'authentication': re.compile(r'auth|login|permission|denied', re.IGNORECASE)
        }

        # Umbrales para alertas
        self.thresholds = {
            'error_rate': 5.0,
            'critical_count': 1,
            'error_count': 10,
            'warning_count': 20
        }

    def analyze(self, log_content: str) -> Dict:
        """
        Analiza el contenido del log y genera métricas

        Args:
            log_content: Contenido del archivo de log
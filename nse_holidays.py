"""NSE index-derivatives (F&O) full-day trading holidays.

Used to count TRADING SESSIONS to the monthly expiry (V9), matching how the
validated Volrix backtest measured DTE (weekends + exchange holidays skipped,
expiry day = 0). Weekend dates are harmless here — weekends are skipped anyway.

Source: NSE holiday circular, via the Volrix market calendar (segment
INDEX_DERIVATIVES, full_day_closed=True). NSE publishes the next year's list in
December — ADD IT HERE when it comes out. The bot warns on Telegram at startup
when the current year isn't covered (DTE may then be off by a day around
holidays).
"""

from datetime import date

NSE_FO_HOLIDAYS = frozenset({
    # 2026
    date(2026, 1, 15),   # Municipal Corporation Election - Maharashtra
    date(2026, 1, 26),   # Republic Day
    date(2026, 2, 15),   # Mahashivratri (Sunday)
    date(2026, 3, 3),    # Holi
    date(2026, 3, 21),   # Id-Ul-Fitr (Saturday)
    date(2026, 3, 26),   # Shri Ram Navami
    date(2026, 3, 31),   # Shri Mahavir Jayanti
    date(2026, 4, 3),    # Good Friday
    date(2026, 4, 14),   # Dr. Baba Saheb Ambedkar Jayanti
    date(2026, 5, 1),    # Maharashtra Day
    date(2026, 5, 28),   # Bakri Id
    date(2026, 6, 26),   # Muharram
    date(2026, 8, 15),   # Independence Day (Saturday)
    date(2026, 9, 14),   # Ganesh Chaturthi
    date(2026, 10, 2),   # Mahatma Gandhi Jayanti
    date(2026, 10, 20),  # Dussehra
    date(2026, 11, 10),  # Diwali-Balipratipada
    date(2026, 11, 24),  # Prakash Gurpurb Sri Guru Nanak Dev
    date(2026, 12, 25),  # Christmas
})

# Last calendar year this list fully covers. Bump when adding a new year.
COVERED_THROUGH_YEAR = 2026

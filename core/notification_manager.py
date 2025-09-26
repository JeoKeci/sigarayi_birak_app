# core/notification_manager.py

from plyer import notification
from .tracker import QuitTracker

class NotificationManager:
    def __init__(self, db_manager):
        self.db_manager = db_manager

    def check_and_send_notifications(self, user_profile):
        if not user_profile:
            return

        quit_date, cigs_per_day, price_per_pack, _, _ = user_profile
        tracker = QuitTracker(quit_date, cigs_per_day, price_per_pack)

        eligible_badges = tracker.get_unlocked_badges()
        awarded_badge_ids = self.db_manager.get_awarded_badge_ids()

        newly_unlocked_badges = [
            badge for badge in eligible_badges if badge['id'] not in awarded_badge_ids
        ]

        for badge in newly_unlocked_badges:
            try:
                title = "Yeni Başarı!"
                message = f"Tebrikler! '{badge['name']}' rozetini kazandınız."

                # Bildirimi gönder
                notification.notify(
                    title=title,
                    message=message,
                    app_name="Sigarayı Bırakma Yardımcısı",
                    timeout=10
                )

                # Simülasyon için print ifadesi
                print(f"--- NOTIFICATION SENT ---")
                print(f"Title: {title}")
                print(f"Message: {message}")
                print(f"-------------------------")

                # Bildirim gönderildikten sonra veritabanına kaydet
                self.db_manager.log_badge_as_awarded(badge['id'])

            except Exception as e:
                print(f"Bildirim gönderme hatası: {e}")

# main.py

from kivymd.app import MDApp
from kivy.uix.screenmanager import ScreenManager
from core.notification_manager import NotificationManager
from screens.home_screen import HomeScreen
from screens.settings_screen import SettingsScreen
from screens.achievements_screen import AchievementsScreen
from screens.symptoms_screen import SymptomsScreen
from screens.craving_log_screen import CravingLogScreen
from screens.privacy_policy_screen import PrivacyPolicyScreen
from screens.daily_log_history_screen import DailyLogHistoryScreen
from database.db_manager import DatabaseManager

class SigarayiBirakApp(MDApp):
    
    def change_theme(self, theme_style):
        self.theme_cls.theme_style = theme_style

    def build(self):
        self.db_manager = DatabaseManager()
        self.notification_manager = NotificationManager(self.db_manager)

        profile_data = self.db_manager.load_user_profile()
        if profile_data:
            self.theme_cls.theme_style = profile_data[3]
        else:
            self.theme_cls.theme_style = "Dark"

        self.theme_cls.primary_palette = "Blue"
        self.title = "Sigarayı Bırakma Yardımcın"
        
        sm = ScreenManager()
        sm.add_widget(HomeScreen(name='home'))
        sm.add_widget(SettingsScreen(name='settings'))
        sm.add_widget(AchievementsScreen(name='achievements'))
        sm.add_widget(SymptomsScreen(name='symptoms'))
        sm.add_widget(CravingLogScreen(name='craving_log'))
        sm.add_widget(DailyLogHistoryScreen(name='daily_log_history'))
        sm.add_widget(PrivacyPolicyScreen(name='privacy_policy'))
        
        if profile_data is None:
            sm.current = 'settings'
        else:
            sm.current = 'home'

        return sm

    def on_start(self):
        """Uygulama başladığında çalışır."""
        profile = self.db_manager.load_user_profile()
        if profile:
            self.notification_manager.check_and_send_notifications(profile)

if __name__ == "__main__":
    SigarayiBirakApp().run()
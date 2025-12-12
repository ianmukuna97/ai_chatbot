from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import VehicleViewSet, schedule_test_drive, chat, get_chat_history, chatbot_page

router = DefaultRouter()
router.register(r'vehicles', VehicleViewSet)


urlpatterns = [
    path('', chatbot_page, name='chatbot_page'),
    path('api/', include(router.urls)),
    path('api/chat/', chat, name='chat'),
    path('api/chat/history/<str:session_id>/', get_chat_history, name='chat-history'),
    path('api/test-drive/', schedule_test_drive, name='schedule-test-drive') 

]
"""
Chatbot App URLs
"""
from django.urls import path
from . import views

urlpatterns = [
    # Main chat page
    path('', views.chat_view, name='chat'),
    # API endpoint for chat messages
    path('api/chat/', views.chat_api, name='chat_api'),
]

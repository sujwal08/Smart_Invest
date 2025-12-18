"""
Chatbot Views
Handles rendering the chat page and processing API requests
"""
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .nlp import process_message


def chat_view(request):
    """
    Render the main chat page
    """
    return render(request, 'chat.html')


@csrf_exempt  # For simplicity in undergraduate project - in production use CSRF tokens
def chat_api(request):
    """
    API endpoint that receives chat messages and returns bot responses
    Expects JSON: {"message": "user's message"}
    Returns JSON: {"response": "bot's response", "timestamp": "..."}
    """
    if request.method == 'POST':
        try:
            # Parse incoming JSON
            data = json.loads(request.body)
            user_message = data.get('message', '').strip()
            
            if not user_message:
                return JsonResponse({
                    'response': 'Please type a message!',
                    'timestamp': None
                })
            
            # Process the message using our NLP module
            bot_response = process_message(user_message)
            
            # Return the response
            return JsonResponse({
                'response': bot_response,
                'timestamp': None  # Frontend will add timestamp
            })
            
        except json.JSONDecodeError:
            return JsonResponse({
                'response': 'Invalid request format',
                'timestamp': None
            }, status=400)
        except Exception as e:
            return JsonResponse({
                'response': f'Sorry, something went wrong: {str(e)}',
                'timestamp': None
            }, status=500)
    
    # Return error for non-POST requests
    return JsonResponse({
        'response': 'Only POST requests are allowed',
        'timestamp': None
    }, status=405)

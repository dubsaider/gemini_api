import os
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
import g_api_view

class GenerateView(APIView):
    """Эндпоинт для генерации ответа через Gemini API"""
    def post(self, request):
        try:
            # Обработка текста и файлов
            message_text = request.data.get('message', '')
            file_paths = []
            
            # Сохранение временных файлов
            for file in request.FILES.getlist('files'):
                file_path = os.path.join('/tmp', file.name)
                with open(file_path, 'wb+') as destination:
                    for chunk in file.chunks():
                        destination.write(chunk)
                file_paths.append(file_path)
            
            # Вызов вашей библиотеки
            result = g_api_view.generate(
                message_text=message_text,
                file_paths=file_paths,
                flag_search=request.data.get('flag_search', False),
                system_instruction=request.data.get('system_instruction', ''),
                model_name=request.data.get('model_name', 'Gemini 2 Flash')
            )
            
            # Очистка временных файлов
            for file_path in file_paths:
                try:
                    os.unlink(file_path)
                except:
                    pass
            
            return Response(result, status=status.HTTP_200_OK)
            
        except Exception as e:
            return Response(
                {'error': str(e)}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

class ClearContextView(APIView):
    """Очистка контекста"""
    def post(self, request):
        try:
            result = g_api_view.clear_context()
            return Response({'status': result}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response(
                {'error': str(e)}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

class ListModelsView(APIView):
    """Получение списка доступных моделей"""
    def get(self, request):
        try:
            from g_api_view.list_models import main as list_models
            result = list_models()
            return Response({'models': result}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response(
                {'error': str(e)}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

class RegisterView(APIView):
    """Регистрация пользователя"""
    def post(self, request):
        try:
            from g_api_view.register import main as register_user
            result = register_user()
            return Response({'status': result}, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response(
                {'error': str(e)}, 
                status=status.HTTP_400_BAD_REQUEST
            )

class GetStatusView(APIView):
    """Проверка статуса API"""
    def get(self, request):
        return Response(
            {'status': 'API работает корректно'}, 
            status=status.HTTP_200_OK
        )
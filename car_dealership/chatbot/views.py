from django.shortcuts import get_object_or_404, render
from rest_framework import viewsets, status
from rest_framework.decorators import api_view, action
from rest_framework.response import Response
from .models import ChatMessage, Vehicle, ChatSession
from .serializers import ChatSessionSerializer, TestDriveRequestSerializer, VehicleSerializer
from .ai_service import CarDealershipAI
import uuid

# Create your views here.
class VehicleViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Vehicle.objects.filter(available=True)
    serializer_class = VehicleSerializer

    @action(detail=False, methods=['get'])
    def search(self, request):
        """Search vehicles by various criteria"""
        queryset = self.get_queryset()

        # Filter by parameters
        make = request.query_params.get('make', None)
        vehicle_type = request.query_params.get('type', None)
        condition = request.query_params.get('condition', None)
        min_price = request.query_params.get('min_price', None)
        max_price = request.query_params.get('max_price', None)

        if make:
            queryset = queryset.filter(make__icontains=make)
        if vehicle_type:
            queryset = queryset.filter(vehicle_type=vehicle_type)
        if condition:
            queryset = queryset.filter(condition=condition)
        if min_price:
            queryset = queryset.filter(price__gte=min_price)
        if max_price:
            queryset = queryset.filter(price__lte=max_price)

        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
    
@api_view(['POST'])
def chat(request):
    """Handle chat messages with Gemini AI"""
    user_message = request.data.get('message')
    session_id = request.data.get('session_id')


    if not user_message:
        return Response(
            {'error': 'Message is required'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # Create or get session
    if not session_id:
        session_id = str(uuid.uuid4())
        session = ChatSession.objects.create(session_id=session_id)
    else:
        session = get_object_or_404(ChatSession, session_id=session_id)


    # Save user message        
    ChatMessage.objects.create(
        session=session,
        role='user',
        content=user_message
    )

    # Get conversation history (last 10 messages for context)
    conversation_history = session.messages.all()[:10]

    # Get vehicle context 
    vehicles = Vehicle.objects.filter(available=True)[:20] # Limit to 20 vehicles for context

    # Intialize AI service
    ai_service = CarDealershipAI()
    vehicle_context = ai_service.get_vehicle_context(vehicles)

    # Generate AI response
    ai_response = ai_service.generate_response(
        user_message,
        list(conversation_history),
        vehicle_context
    )

    # Save assistant message
    ChatMessage.objects.create(
        session=session,
        role='assistant',
        content=ai_response
    )

    return Response({
        'session_id': session_id,
        'message': ai_response
    })

@api_view(['POST'])
def schedule_test_drive(request):
    """Schedule a test drive request"""
    serializer = TestDriveRequestSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(
            { 
                'message': 'Test drive scheduled successfully!',
                'data': serializer.data
            },
            status=status.HTTP_201_CREATED
        )
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_chat_history(request, session_id):
    """Retrieve chat history for a session"""
    session = get_object_or_404(ChatSession, session_id=session_id)
    serializer = ChatSessionSerializer(session)
    return Response(serializer.data)

def chatbot_page(request):
    """Render the chatbot frontend"""
    return render(request, 'index.html')
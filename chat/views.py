
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from chat.services.llm_service import (
    AIConfigurationError,
    AIRateLimitError,
    AIServiceError,
    AIUnavailableError,
    generate_answer,
)

from .serializers import ChatRequestSerializer


class ChatView(APIView):
    def post(self, request):
        serializer = ChatRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        message = serializer.validated_data["message"]

        try:
            answer = generate_answer(message)

        except AIRateLimitError:
            return Response(
                {
                    "error": (
                        "The AI request limit has been reached. "
                        "Please try again later."
                    )
                },
                status=status.HTTP_429_TOO_MANY_REQUESTS,
            )

        except (AIConfigurationError, AIUnavailableError):
            return Response(
                {"error": "The AI service is temporarily unavailable."},
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )

        except AIServiceError:
            return Response(
                {"error": "Unable to generate an answer. Please try again."},
                status=status.HTTP_502_BAD_GATEWAY,
            )

        return Response(
            {
                "answer": answer,
                "note": (
                    "AI-generated responses may contain mistakes. "
                    "Please verify important information."
                ),
            },
            status=status.HTTP_200_OK,
        )

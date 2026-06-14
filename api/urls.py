from django.urls import path
from users import views as UserViews
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView




urlpatterns = [
    path('register/',UserViews.RegisterView.as_view()),

    # Endpoint to login and receive pairs of tokens (access & refresh)
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    
    # Endpoint to get a new access token using a refresh token
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    path('profile/',UserViews.ProfileView.as_view())
]

    

"""
URL configuration for cake_management project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from accounts.views import *
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from cakes.views import *
from orders.views import *
from customizations.views import *
from reviews.views import *
from dashboard.views import *


urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/register/', RegisterView.as_view(), name='register'),
    # path('accounts/login/', TokenObtainPairView.as_view(), name='login'),
    path('accounts/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('accounts/login/',CustomerLoginView.as_view(),name='login'),
    path('accounts/protected/',ProtectedTestView.as_view(),name='protected'),  
    path('accounts/admin-login/',TokenObtainPairView.as_view(),name='admin-login'),

    # Cake APIs
    path('cakes/', CakeListView.as_view(), name='cake-list'),
    path('cakes/<int:pk>/', CakeDetailView.as_view(), name='cake-detail'),
    path('cakes/add/', CakeCreateView.as_view(), name='cake-create'),
    path('cakes/update/<int:pk>/', CakeUpdateView.as_view(), name='cake-update'),
    path('cakes/delete/<int:pk>/', CakeDeleteView.as_view(), name='cake-delete'),

    # order APIs 
    path('orders/create/', OrderCreateView.as_view(), name='order-create'),
    path('orders/my-orders/', MyOrdersView.as_view(), name='my-orders'),
    path('orders/all/', AllOrdersView.as_view(), name='all-orders'),
    path('orders/update-status/<int:pk>/', UpdateOrderStatusView.as_view(), name='update-order-status'),
    path('orders/cancel/<int:pk>/',CustomerCancelOrderView.as_view(),name='cancel-order'),
   
    # customizations API
    path('customization/create/',CustomizationRequestCreateView.as_view(),name='customization-create'),
    path('customization/cancel/<int:pk>/',CancelCustomizationRequestView.as_view(),name='cancel-customization'),
    path('customization/admin/requests/',AdminCustomizationListView.as_view(),name='admin-customization-list'),
    path('customization/admin/quotation/<int:pk>/',AdminQuotationView.as_view(),name='admin-quotation'),
    path('customization/respond/<int:pk>/',CustomerQuotationResponseView.as_view(),name='customer-quotation-response'),

    # reviews API
    path('reviews/add/', AddReviewView.as_view(), name='add-review'),
    path('reviews/all/', ViewAllReviewsView.as_view(), name='all-reviews'),
    path('reviews/my-reviews/', MyReviewsView.as_view(), name='my-reviews'),
    path('reviews/delete/<int:pk>/', DeleteReviewView.as_view(), name='delete-review'),

    # dashboard API
    path('dashboard/statistics/',DashboardStatisticsView.as_view(),name='dashboard-statistics'),
]





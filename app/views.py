from django.shortcuts import render,redirect,get_object_or_404
from .filters import ProductFilter
from .serializers import ProductSerializer
from .models import Tasks
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Product


# Create your views here.
@login_required
def add_task(request):
    if request.method == 'POST':
        task=request.POST.get('task')

        Tasks.objects.create(
            task=task
        ) 
        return redirect('display') 
        
    tasks=Tasks.objects.all()  
    return render(request,'index.html',{'tasks':tasks})

@login_required
def delete_task(request,id):
    deltask=get_object_or_404(Tasks,id=id)
    deltask.delete()
    return redirect('display')

@login_required
def complete_task(request,id):
    completetask=get_object_or_404(Tasks,id=id)
    completetask.completed = not completetask.completed
    completetask.save()
    return redirect('display')

#authentication
def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})

def user_login(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('display')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

@login_required
def user_logout(request):
    logout(request)
    return redirect('login')

#admin
@login_required
def staff_page(request):
    if request.user.is_staff:
        return HttpResponse("Welcome Staff User")
    else:
        return HttpResponse("Access Denied")
    
#after create superuser
@login_required
def admin_page(request):
    if request.user.is_superuser:
        return HttpResponse("Welcome Admin")
    else:
        return HttpResponse("Only Admin Allowed")

#GET
@api_view(['GET'])
def product_list(request):
    products = Product.objects.all()
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data)

#POST
@api_view(['POST'])
def product_create(request):
    serializer = ProductSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)

#PUT
@api_view(['PUT'])
def product_update(request, pk):
    try:
        product = Product.objects.get(id=pk)
    except Product.DoesNotExist:
        return Response({"error": "Product Not Found"})
    serializer = ProductSerializer(product, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)

#DELETE
@api_view(['DELETE'])
def product_delete(request, pk):
    try:
        product = Product.objects.get(id=pk)
    except Product.DoesNotExist:
        return Response({"error": "Product not found"})
    product.delete()
    return Response({"message": "product deleted successfully"})

#GET ONLY One PRODUCT
@api_view(['GET'])
def product_get(request, pk):
    try:
        product = Product.objects.get(id=pk)
    except Product.DoesNotExist:
        return Response({"error": "Product Not Found"})
    serializer = ProductSerializer(product)
    return Response(serializer.data)


#API CRUD using Mixins
from rest_framework import mixins, generics
from .models import Student
from .serializers import StudentSerializer

#get&post
class StudentListCreate(mixins.ListModelMixin,mixins.CreateModelMixin,
                        generics.GenericAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    def get(self, request):
        return self.list(request)
    def post(self, request):
        return self.create(request)

# retrieve(single)&update&delete
class StudentDetail(mixins.RetrieveModelMixin,
                    mixins.UpdateModelMixin,
                    mixins.DestroyModelMixin,
                    generics.GenericAPIView):
    
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    def get(self, request, pk):
        return self.retrieve(request, pk=pk)
    
    def put(self, request, pk):
        return self.update(request, pk=pk)
    
    def delete(self, request, pk):
        return self.destroy(request, pk=pk)
    
#generics
#get&post
class StudentListCreate(generics.ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

#retrieve(single)&update&delete
class StudentDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer






#Viewset
from rest_framework.viewsets import ModelViewSet
from .serializers import StudentSerializer

class StudentViewSet(ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer



#filter in django
@api_view(['GET'])
def product_lists(request):
    queryset = Product.objects.all()
#filtering
    product_filter = ProductFilter(request.GET, queryset=queryset)
    queryset = product_filter.qs
#search
    search = request.GET.get('search')
    if search:
        queryset = queryset.filter(name__icontains=search)
#ordering
    ordering = request.GET.get('ordering')
    if ordering:
        queryset = queryset.order_by(ordering)
    serializer = ProductSerializer(queryset, many=True)
    return Response(serializer.data)
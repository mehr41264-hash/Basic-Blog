from django.views.generic import ListView,UpdateView,CreateView,DeleteView,DetailView
from django.urls import reverse_lazy
from .models import Post

# Create your views here.
class PostListView(ListView):
    model = Post
    template_name = 'postlist.html'
    context_object_name = 'posts'

class PostDetailView(DetailView):
    model = Post
    template_name = 'postdetail.html'
    context_object_name = 'post'

class PostCreateView(CreateView):
    model = Post
    template_name = 'postform.html'
    fields = ['title', 'content']

class PostUpdateView(UpdateView):
    model = Post
    template_name = 'postform.html'
    fields = ['title', 'content']

class PostDeleteView(DeleteView):
    model = Post
    template_name = 'postdelete.html'
    success_url = reverse_lazy('post_list')
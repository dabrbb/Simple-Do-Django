from django.shortcuts import redirect, get_object_or_404
from django.shortcuts import render
from django.views.generic import ListView, CreateView, View
from django.urls import reverse_lazy
from .models import Task

# Create your views here.
class TaskListView(ListView):
    model = Task
    template_name = 'todo/task_list.html'
    context_object_name = 'tasks'

class TaskCreateView(CreateView):
    model = Task
    fields = ['title', 'description']
    template_name = 'todo/task_form.html'
    success_url = reverse_lazy('task_list')

class TaskDeleteView(View):
    model = Task
    success_url = reverse_lazy('task_list')

    def get(self, request, pk):
        task = get_object_or_404(Task, pk=pk)
        task.delete()
        return redirect('task_list')
    
class TaskCompleteView(View):

    def get(self, request, pk):
        task = get_object_or_404(Task, pk=pk)
        task.is_completed = not task.is_completed
        task.save()
        return redirect('task_list')
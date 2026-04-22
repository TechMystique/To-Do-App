from django.shortcuts import get_object_or_404, render,redirect
from .forms import todoForm
from .models import todoModel


# Create your views here.

def task(request):
    form = todoForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('/')

    tasks = todoModel.objects.all().order_by('-id')

    return render(request, 'to-do.html', {
        'form': form,
        'tasks': tasks
    })
    # Shows form + list of tasks
    # Usually: create + display todos





def completed(request, id):
    tasks = get_object_or_404(todoModel, id=id)
    tasks.completed = True
    tasks.save()
    return redirect('/')
    # Example: /completed/3/
    # Sets completed = True





def delete(request, id):
    tasks = get_object_or_404(todoModel, id=id)
    tasks.delete()
    return redirect('/')
    # Example: /delete/5/
    # Removes item from database





def toggle(request, id):
    task = todoModel.objects.get(id=id)
    task.completed = not task.completed
    task.save()
    return redirect('/')
    # Completed → Pending
    # Pending → Completed
    # Uses: task.completed = not task.completed






# ==============summery=====================

# todo_view → shows + adds tasks
# complete_task → marks done
# delete_task → removes task
# toggle_task → switches state (recommended)


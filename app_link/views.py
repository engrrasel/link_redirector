from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, HttpResponseRedirect
from .models import RedirectLink
from .forms import RedirectLinkForm

def normalize_path(p: str) -> str:
    if not p:
        return '/'
    p = p.strip()
    if not p.startswith('/'):
        p = '/' + p
    return p


def create_redirect(request):
    """
    মূল পেজ — add, edit, delete, search সব এখানেই।
    """
    # 🧭 Search query
    query = request.GET.get('q', '')

    # 🧩 Delete action
    delete_id = request.GET.get('delete')
    if delete_id:
        RedirectLink.objects.filter(id=delete_id).delete()
        return redirect('create_redirect')

    # ✏️ Edit action
    edit_id = request.GET.get('edit')
    if edit_id:
        link = get_object_or_404(RedirectLink, id=edit_id)
    else:
        link = None

    # 📝 Form handling
    if request.method == 'POST':
        if edit_id:
            form = RedirectLinkForm(request.POST, instance=link)
        else:
            form = RedirectLinkForm(request.POST)

        if form.is_valid():
            obj = form.save(commit=False)
            obj.from_path = normalize_path(obj.from_path)
            obj.save()
            return redirect('create_redirect')
    else:
        form = RedirectLinkForm(instance=link)

    # 🔍 Filter by search
    if query:
        links = RedirectLink.objects.filter(from_path__icontains=query)
    else:
        links = RedirectLink.objects.all().order_by('-created_at')

    context = {
        'form': form,
        'links': links,
        'query': query,
        'edit_id': edit_id,
    }
    return render(request, 'app_link/create.html', context)


def redirect_view(request, path=''):
    incoming = '/' + path if not path.startswith('/') else path
    try:
        link = RedirectLink.objects.get(from_path=incoming)
        return HttpResponseRedirect(link.to_url)
    except RedirectLink.DoesNotExist:
        return HttpResponse("No redirect found for this path.", status=404)

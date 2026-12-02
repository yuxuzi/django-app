from django.views.generic import ListView

from .models import Note


class NoteListView(ListView):  # type: ignore[type-arg]  # generic only in the stubs
    """Lists notes, newest first, using the note_list template."""

    model = Note
    template_name = "notes/note_list.html"
    context_object_name = "notes"

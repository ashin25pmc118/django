from django.db.models import F
from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.views import generic
from django.contrib import messages

from .models import Choice, Question

class IndexView(generic.ListView):
    template_name = "polls/index.html"
    context_object_name = "latest_question_list"

    def get_queryset(self):
        """Return the latest questions, filtering by search query if present."""
        query = self.request.GET.get('q')
        if query:
            # Filters questions containing the search term
            return Question.objects.filter(question_text__icontains=query).order_by("id")
        return Question.objects.order_by("id")

    def get(self, request, *args, **kwargs):
        # Check if the request is an AJAX/Fetch call for dynamic searching
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            self.object_list = self.get_queryset()
            query = request.GET.get('q', '')
            heading = f"Search Results for '{query}'" if query else "Active Polls"
            
            # Return partial response for the dynamic search interface
            return render(request, "polls/index.html", {
                'latest_question_list': self.object_list,
                'is_ajax': True,
                'dynamic_heading': heading
            })
        return super().get(request, *args, **kwargs)

class DetailView(generic.DetailView):
    model = Question
    template_name = "polls/detail.html"

class ResultsView(generic.DetailView):
    model = Question
    template_name = "polls/results.html"

def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    try:
        selected_choice = question.choice_set.get(pk=request.POST["choice"])
    except (KeyError, Choice.DoesNotExist):
        # Redisplay the question voting form with an error message
        return render(request, "polls/detail.html", {
            "question": question,
            "error_message": "Please select an option before voting.",
        })
    else:
        # Use F() to avoid race conditions when incrementing votes
        selected_choice.votes = F("votes") + 1
        selected_choice.save()
        # Provide user feedback after a successful vote
        messages.success(request, f"Your vote for '{selected_choice.choice_text}' was recorded!")
        return HttpResponseRedirect(reverse("polls:results", args=(question.id,)))
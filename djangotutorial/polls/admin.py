from django.contrib import admin
from .models import Question, Choice


class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 3   # Shows 3 empty choice fields by default


class QuestionAdmin(admin.ModelAdmin):
    fieldsets = [
        (None, {
            "fields": ["question_text"]
        }),
        ("Date information", {
            "fields": ["pub_date"],
            "classes": ["collapse"],  # Makes this section collapsible
        }),
    ]

    inlines = [ChoiceInline]


admin.site.register(Question, QuestionAdmin)

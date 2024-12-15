from django.shortcuts import render
from django.views import View


class GuessView(View):
    def get(self, request, code):
        return render(request, "guess/guess.html", {"code": code})

    def post(self, request, code):
        return render(request, "guess/guess.html", {"code": code})
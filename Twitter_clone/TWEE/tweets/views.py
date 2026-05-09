
# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Tweet
from .forms import TweetForm

@login_required
def timeline(request):
    tweets = Tweet.objects.all().order_by('-created_at')
    form = TweetForm()

    if request.method == 'POST':
        form = TweetForm(request.POST, request.FILES)
        if form.is_valid():
            tweet = form.save(commit=False)
            tweet.user = request.user
            tweet.save()
            return redirect('timeline')

    return render(request, 'tweets/timeline.html', {
        'tweets': tweets,
        'form': form
    })

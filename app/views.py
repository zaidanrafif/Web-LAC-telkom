from .models import User
from .forms import RegistrationForm
from django.urls import reverse
from .forms import LoginForm
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.shortcuts import get_object_or_404, render
from . models import Question


from django.shortcuts import render, redirect
from .models import SpeakAboutThePhoto
from django.contrib.auth.decorators import login_required
from .models import User
from .forms import CustomUserCreationForm, CustomUserChangeForm
from django.shortcuts import render
from django.shortcuts import render, get_object_or_404
# from .models import QuizSession, Question, UserAnswer
from django.utils import timezone
from django.shortcuts import render, get_object_or_404, redirect
from .models import WriteAboutThePhoto ,ReadAndSelect, SpeakAboutThePhoto, SpeakAboutThePhoto, ListenThenSpeak, ReadThenSpeak, SpeakingSample, ListenAndType, WritingSample, ReadAloud
from django.contrib import messages


from django.shortcuts import render, get_object_or_404, redirect
from .models import Question

from django.shortcuts import render

from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import ReadandComplete
from .models import FillTheBlanks


def cocok(request):
    question = Question.objects.get(id=1)  # Fetch the first question
    if request.method == 'POST':
        answer_text = request.POST.get('answer')
        answer = Answer.objects.create(
            question=question, text=answer_text, is_correct=(answer_text.lower() == 'yes'))
        return render(request, 'cocok.html', {'question': question, 'submitted': True, 'answer': answer})
    return render(request, 'cocok.html', {'question': question, 'submitted': False})


def essay_view(request, question_id):
    question = get_object_or_404(QuestionEssay, pk=question_id)

    if request.method == 'POST':
        form = AnswerEssayForm(request.POST)
        if form.is_valid():
            answer = form.save(commit=False)
            answer.question = question
            answer.save()
            return HttpResponse("Your answer has been submitted.")
    else:
        form = AnswerEssayForm()

    return render(request, 'essay1.html', {'question': question, 'form': form})


def registration(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/login1')
    else:
        form = RegistrationForm()

    return render(request, 'register1.html', {'form': form})


def show(request):
    userss = User.objects.all()
    return render(request, 'show.html', {'users': userss})




def login_view(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            try:
                user = User.objects.get(email=email)
                if user.password == password:  # Simple check, consider hashing passwords
                    request.session['user_id'] = user.id
                    # Redirect to the index page or any other page
                    return redirect(reverse('index'))
                else:
                    messages.error(request, 'Invalid email or password')
            except User.DoesNotExist:
                messages.error(request, 'Invalid email or password')
    else:
        form = RegistrationForm()
    return render(request, 'login1.html', {'form': form})


def recordgambar(request):
    return render(request, 'recordgambar.html')


def record(request):
    return render(request, 'record.html')


def essay1(request):
    return render(request, 'essay1.html')


def login1(request):
    return render(request, 'login1.html')


def register1(request):
    return render(request, 'register1.html')


def essay(request):
    return render(request, 'essay.html')


def testjundi(request):
    return render(request, 'testjundi.html')

def paymentdetails(request):
    return render(request, 'paymentdetails.html')


def coba(request):
    return render(request, 'coba.html')


def about(request):
    return render(request, 'about.html')


def aatest(request):
    return render(request, 'aatest.html')


def isikata(request):
    passage = get_object_or_404(Passage)
    question = get_object_or_404(Question, passage=passage)
    context = {
        'passage': passage,
        'question': question
    }
    print(context)
    return render(request, 'isikata.html', context)


def summarize(request):
    passage = get_object_or_404(Passage, pk=1)
    context = {
        'passage': passage
    }
    print(context)
    return render(request, 'summarize.html', context)


def score(request):
    return render(request, 'score.html')


def statement(request):
    if request.method == 'POST':
        form = VoiceNoteForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('statement')
    else:
        form = VoiceNoteForm()

    voice_notes = VoiceNote.objects.all()
    return render(request, 'statement.html', {'form': form, 'voice_notes': voice_notes})

def accordion (request): 
    return render(request, 'accordion.html')
def alerts (request): 
    return render(request, 'alerts.html')
def avatar (request): 
    return render(request, 'avatar.html')
def background (request): 
    return render(request, 'background.html')
def badge (request): 
    return render(request, 'badge.html')
def blog_details (request): 
    return render(request, 'blog-details.html')
def blog_edit (request): 
    return render(request, 'blog-edit.html')
def blog (request): 
    return render(request, 'blog.html')
def border (request): 
    return render(request, 'border.html')
def breadcrumbs (request): 
    return render(request, 'breadcrumbs.html')
def buttons (request): 
    return render(request, 'buttons.html')
def calendar2 (request): 
    return render(request, 'calendar2.html')
def cards (request): 
    return render(request, 'cards.html')
def carousel (request): 
    return render(request, 'carousel.html')
def cart (request): 
    return render(request, 'cart.html')
def chart_chartjs (request): 
    return render(request, 'chart-chartjs.html')
def chart_echart (request): 
    return render(request, 'chart-echart.html')
def chart_flot (request): 
    return render(request, 'chart-flot.html')
def chart_morris (request): 
    return render(request, 'chart-morris.html')
def chart_nvd3 (request): 
    return render(request, 'chart-nvd3.html')
def chat (request): 
    return render(request, 'chat.html')
def checkout (request): 
    return render(request, 'checkout.html')
def checkoutbaru (request): 
    return render(request, 'checkoutbaru.html')
def client_create (request): 
    return render(request, 'client-create.html')
def clients (request): 
    return render(request, 'clients.html')
def colors (request): 
    return render(request, 'colors.html')
def construction (request): 
    return render(request, 'construction.html')
def counters (request): 
    return render(request, 'counters.html')
def datatable (request): 
    return render(request, 'datatable.html')
def display (request): 
    return render(request, 'display.html')
def dropdown (request): 
    return render(request, 'dropdown.html')
def empty (request): 
    return render(request, 'empty.html')
def error404 (request): 
    return render(request, 'error404.html')
def error500 (request): 
    return render(request, 'error500.html')
def error501 (request): 
    return render(request, 'error501.html')
def faq (request): 
    return render(request, 'faq.html')
def file_attachments (request): 
    return render(request, 'file-attachments.html')
def file_manager_1 (request): 
    return render(request, 'file-manager-1.html')
def file_manager_2 (request): 
    return render(request, 'file-manager-2.html')
def file_manager (request): 
    return render(request, 'file-manager.html')
def flex (request): 
    return render(request, 'flex.html')
def footers (request): 
    return render(request, 'footers.html')
def forgot_password (request): 
    return render(request, 'forgot-password.html')
def form_advanced (request): 
    return render(request, 'form-advanced.html')
def form_editable (request): 
    return render(request, 'form-editable.html')
def form_elements (request): 
    return render(request, 'form-elements.html')
def form_layouts (request): 
    return render(request, 'form-layouts.html')
def form_validation (request): 
    return render(request, 'form-validation.html')
def form_wizard (request): 
    return render(request, 'form-wizard.html')
def gallery (request): 
    return render(request, 'gallery.html')
def height (request): 
    return render(request, 'height.html')
def icons (request): 
    return render(request, 'icons.html')
def icons2 (request): 
    return render(request, 'icons2.html')
def icons3 (request): 
    return render(request, 'icons3.html')
def icons4 (request): 
    return render(request, 'icons4.html')
def icons5 (request): 
    return render(request, 'icons5.html')
def icons6 (request): 
    return render(request, 'icons6.html')
def icons7 (request): 
    return render(request, 'icons7.html')
def icons8 (request): 
    return render(request, 'icons8.html')
def icons9 (request): 
    return render(request, 'icons9.html')
def icons10 (request): 
    return render(request, 'icons10.html')
def index (request): 
    return render(request, 'index.html')
def invoice_create (request): 
    return render(request, 'invoice-create.html')
def invoice_details (request): 
    return render(request, 'invoice-details.html')
def invoice_edit (request): 
    return render(request, 'invoice-edit.html')
def invoice_list (request): 
    return render(request, 'invoice-list.html')
def invoice_timelog (request): 
    return render(request, 'invoice-timelog.html')
def landing (request): 
    return render(request, 'landing.html')
def loaders (request): 
    return render(request, 'loaders.html')
def lockscreen (request): 
    return render(request, 'lockscreen.html')
def login (request): 
    return render(request, 'login.html')


def logout(request):
    return render(request, 'logout.html')


def register(request):
    return render(request, 'register.html')


def EssayQuestion(request):
    # Ambil 'id' atau parameter lain dari request jika diperlukan

    # Menggunakan get_object_or_404 dengan kriteria pencarian
    passage = get_object_or_404(Passage)
    question = get_object_or_404(Question, passage=passage)
    question2 = get_object_or_404(Question2, question=question)

    context = {
        'passage': passage,
        'question': question,
        'question2': question2
    }

    print("TESTTTT")
    print(context)

    return render(request, 'EssayQuestion.html', context)


def soal(request):
    passage = get_object_or_404(Passage)
    question = get_object_or_404(Question, passage=passage)
    options = Option.objects.filter(question=question)
    context = {
        'passage': passage,
        'question': question,
        'options': options
    }
    return render(request, 'soal.html', context)


def testinfo(request):
    # title = get_object_or_404(Title)
    # duration = get_object_or_404(Duration, title=title)
    # context = {
    #     'title': title,
    #     'duration': duration
    # }
    return render(request, 'test.html')


def institutions(request):
    return render(request, 'institutions.html')


def kuis(request):
    task_id = 2  # Manually specified task ID
    # Fetching quiz based on the task field
    kuis = get_object_or_404(Kuis, task=task_id)

    if request.method == 'POST':
        selected_option = request.POST.get('option')
        # Process the selected option
        # For example, save it to the database or check if it's correct

        # Redirect to a specific view or handle the post submission
        return redirect('kuis2')  # Adjust this to the appropriate view

    return render(request, 'kuis.html', {'kuis': kuis})


# def kuis2(request):
#     kuis = get_object_or_404(Kuis, task=1)  # Mengambil kuis dengan task=1

#     if request.method == 'POST':
#         selected_option = request.POST.get('option')
#         # Simpan atau proses jawaban yang dipilih
#         # Misalnya simpan ke database atau cek jawaban benar/salah

#         # Redirect ke halaman berikutnya atau ke halaman yang sama
#         return redirect('kuis3')

#     return render(request, 'kuis2.html', {'kuis': kuis})

# def kuis3(request):
#     # Filter tasks untuk hanya menampilkan yang levelnya 1
#     kuis = Kuis.objects.filter(task=1)
#     return render(request, 'kuis3.html', {'kuiss': kuis})


def kuis3(request):
    task_id = 3  # Manually specified task ID
    # Fetching quiz based on the task field
    kuis = get_object_or_404(Kuis, task=task_id)

    if request.method == 'POST':
        selected_option = request.POST.get('option')
        # Process the selected option
        # For example, save it to the database or check if it's correct

        # Redirect to a specific view or handle the post submission
        # return redirect('kuis4')  # Adjust this to the appropriate view

    return render(request, 'kuis.html', {'kuis': kuis})


def kuis4(request, task_id):
    if request.method == 'POST':
        audio_file = request.POST.get('audio_file')
        correct_answer = request.POST.get('correct_answer')
        replays_left = request.POST.get('replays_left')

        Quiz.objects.create(
            audio_file=audio_file,
            correct_answer=correct_answer,
            replays_left=replays_left
        )

        # Redirect to a view that lists quizzes or wherever you want
        return redirect('kuis')

    return render(request, 'kuis4.html')


def result_view(request):
    answers = Answer.objects.all()
    return render(request, 'result.html', {'answers': answers})


def registration(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            # Ganti 'login' dengan nama URL untuk halaman login
            return redirect('login')
    else:
        form = RegistrationForm()

    return render(request, 'register1.html', {'form': form})


def testenglis(request):
    return render(request, 'testenglis.html')


def practice(request):
    return render(request, 'practice.html')


def jumlahtest(request):
    return render(request, 'jumlahtest.html')

def real_session(request):
    return render(request, 'realorfake.html')

def find_session(request):
    return render(request, 'findsession.html')

def durasihasil(request):
    return render(request, 'durasihasil.html')

def mixedsession(request):
    return render(request, 'mixedsession.html')

def writingsession(request):
    return render(request, 'writingsession.html')

def speakingsession(request):
    return render(request, 'speakingsession.html')

def fill_in_the_blanks_view(request):
    questions_fill = FillTheBlanks.objects.all().order_by('fill_in_the_blanks_id')   # Ambil semua soal untuk pagination
    paginator = Paginator(questions_fill, 1)  # Tampilkan 1 soal per halaman

    # Reset page number if 'reset' parameter is in GET request
    if 'reset' in request.GET:
        request.session['page'] = 1

    # Get page number from session or start from the first page
    page_number = request.session.get('page', 1)

    try:
        questions_page = paginator.page(page_number)
    except PageNotAnInteger:
        questions_page = paginator.page(1)
    except EmptyPage:
        return redirect('app:listen_and_type_view')  # Redirect to another view if no more questions

    if request.method == 'POST':
        if 'next' in request.POST:
            # Determine the next page
            next_page_number = questions_page.next_page_number() if questions_page.has_next() else None

            if next_page_number:
                request.session['page'] = next_page_number
                return redirect('app:fill_in_the_blanks_view')
            else:
                return redirect('app:listen_and_type_view')  # Redirect if no more questions

    # Save the page number in the session
    request.session['page'] = page_number

    context = {
        'questions_page': questions_page,
    }

    return render(request, 'isikata2.html', context)



# def isikata3(request):
#     read_id = 1
#     soals = get_object_or_404(ReadandComplete, readid=read_id)
#     return render(request, 'isikata3.html', {'soals': soals})

def read_and_complete_view(request):
    soals = ReadandComplete.objects.all()
    return render(request, 'isikata3.html', {'soals': soals})

# def read_and_complete_view(request):
#     soal_complete = ReadAloud.objects.all()
#     paginator = Paginator(soal_complete, 1)

#     # Reset page number if 'reset' parameter is in GET request
#     if 'reset' in request.GET:
#         request.session['page'] = 1

#     # Get page number from session or start from the first page
#     page_number = request.session.get('page', 1)

#     try:
#         questions_page = paginator.page(page_number)
#     except PageNotAnInteger:
#         questions_page = paginator.page(1)
#     except EmptyPage:
#         return redirect('app:interactive_session')  # Redirect to the next view if no more questions

#     if request.method == 'POST':
#         # Handle the form submission logic if needed
#         next_page_number = questions_page.next_page_number() if questions_page.has_next() else None

#         if next_page_number:
#             request.session['page'] = next_page_number
#             return redirect('app:read_and_complete_view')
#         else:
#             return redirect('app:interactive_session')  # Redirect to the next view if no more questions

#     request.session['page'] = page_number

#     context = {
#         'questions_page': questions_page,
#     }

#     return render(request, 'isikata3.html', context)


# def soalchat(request):
#     return render(request, 'soalchat.html')

from django.http import HttpResponse
from .models import ListenAndRespond, ResponseOption

def listen_and_respond_view(request):
    if request.method == "POST":
        question_id = request.POST.get("question_id")
        selected_option_id = request.POST.get("selected_option")

        question = get_object_or_404(ListenAndRespond, pk=question_id)
        selected_option = get_object_or_404(ResponseOption, pk=selected_option_id)

        is_correct = selected_option.is_correct
        result = "Correct!" if is_correct else "Incorrect!"
        result_class = "chat-right-correct" if is_correct else "chat-right-incorrect"

        return JsonResponse({
            'result': result,
            'result_class': result_class,
            'is_correct': is_correct
        })

    else:
        questions = ListenAndRespond.objects.all()
        return render(request, 'soalchat.html', {'questions': questions})

# Fungsi lain tetap sama


def accordion(request):
    return render(request, 'accordion.html')


def alerts(request):
    return render(request, 'alerts.html')


def avatar(request):
    return render(request, 'avatar.html')


def background(request):
    return render(request, 'background.html')


def badge(request):
    return render(request, 'badge.html')


def blog_details(request):
    return render(request, 'blog-details.html')


def ListenQuestion(request):
    return render(request, 'ListenQuestion.html')


def blog_edit(request):
    return render(request, 'blog-edit.html')


def blog(request):
    return render(request, 'blog.html')


def border(request):
    return render(request, 'border.html')


def breadcrumbs(request):
    return render(request, 'breadcrumbs.html')


def buttons(request):
    return render(request, 'buttons.html')


def calendar2(request):
    return render(request, 'calendar2.html')


def cards(request):
    return render(request, 'cards.html')


def carousel(request):
    return render(request, 'carousel.html')


def cart(request):
    return render(request, 'cart.html')


def chart_chartjs(request):
    return render(request, 'chart-chartjs.html')


def chart_echart(request):
    return render(request, 'chart-echart.html')


def chart_flot(request):
    return render(request, 'chart-flot.html')


def chart_morris(request):
    return render(request, 'chart-morris.html')


def chart_nvd3(request):
    return render(request, 'chart-nvd3.html')


def chat(request):
    return render(request, 'chat.html')


def checkout(request):
    return render(request, 'checkout.html')


def client_create(request):
    return render(request, 'client-create.html')


def clients(request):
    return render(request, 'clients.html')


def colors(request):
    return render(request, 'colors.html')


def construction(request):
    return render(request, 'construction.html')


def counters(request):
    return render(request, 'counters.html')


def datatable(request):
    return render(request, 'datatable.html')


def display(request):
    return render(request, 'display.html')


def dropdown(request):
    return render(request, 'dropdown.html')


def empty(request):
    return render(request, 'empty.html')


def error404(request):
    return render(request, 'error404.html')


def error500(request):
    return render(request, 'error500.html')


def error501(request):
    return render(request, 'error501.html')


def faq(request):
    return render(request, 'faq.html')


def file_attachments(request):
    return render(request, 'file-attachments.html')


def file_manager_1(request):
    return render(request, 'file-manager-1.html')


def file_manager_2(request):
    return render(request, 'file-manager-2.html')


def file_manager(request):
    return render(request, 'file-manager.html')


def flex(request):
    return render(request, 'flex.html')


def footers(request):
    return render(request, 'footers.html')


def forgot_password(request):
    return render(request, 'forgot-password.html')


def form_advanced(request):
    return render(request, 'form-advanced.html')


def form_editable(request):
    return render(request, 'form-editable.html')


def form_elements(request):
    return render(request, 'form-elements.html')


def form_layouts(request):
    return render(request, 'form-layouts.html')


def form_validation(request):
    return render(request, 'form-validation.html')


def form_wizard(request):
    return render(request, 'form-wizard.html')


def gallery(request):
    return render(request, 'gallery.html')


def height(request):
    return render(request, 'height.html')


def icons(request):
    return render(request, 'icons.html')


def icons2(request):
    return render(request, 'icons2.html')


def icons3(request):
    return render(request, 'icons3.html')


def icons4(request):
    return render(request, 'icons4.html')


def icons5(request):
    return render(request, 'icons5.html')


def icons6(request):
    return render(request, 'icons6.html')


def icons7(request):
    return render(request, 'icons7.html')


def icons8(request):
    return render(request, 'icons8.html')


def icons9(request):
    return render(request, 'icons9.html')


def icons10(request):
    return render(request, 'icons10.html')


def index(request):
    return render(request, 'index.html')


def invoice_create(request):
    return render(request, 'invoice-create.html')


def invoice_details(request):
    return render(request, 'invoice-details.html')


def invoice_edit(request):
    return render(request, 'invoice-edit.html')


def invoice_list(request):
    return render(request, 'invoice-list.html')


def invoice_timelog(request):
    return render(request, 'invoice-timelog.html')


def landing(request):
    return render(request, 'landing.html')


def loaders(request):
    return render(request, 'loaders.html')


def lockscreen(request):
    return render(request, 'lockscreen.html')


def login(request):
    return render(request, 'login.html')


def mail_compose(request):
    return render(request, 'mail-compose.html')


def mail_inbox(request):
    return render(request, 'mail-inbox.html')


def mail_read(request):
    return render(request, 'mail-read.html')


def mail_settings(request):
    return render(request, 'mail-settings.html')


def maps(request):
    return render(request, 'maps.html')


def maps1(request):
    return render(request, 'maps1.html')


def maps2(request):
    return render(request, 'maps2.html')


def margin(request):
    return render(request, 'margin.html')


def mediaobject(request):
    return render(request, 'mediaobject.html')


def modal(request):
    return render(request, 'modal.html')


def navigation(request):
    return render(request, 'navigation.html')


def notify(request):
    return render(request, 'notify.html')


def offcanvas(request):
    return render(request, 'offcanvas.html')


def opacity(request):
    return render(request, 'opacity.html')


def padding(request):
    return render(request, 'padding.html')


def pagination(request):
    return render(request, 'pagination.html')


def panels(request):
    return render(request, 'panels.html')


def position(request):
    return render(request, 'position.html')


def pricing(request):
    return render(request, 'pricing.html')


def product_details(request):
    return render(request, 'product-details.html')


def products(request):
    return render(request, 'products.html')


def profile(request):
    return render(request, 'profile.html')


def progress(request):
    return render(request, 'progress.html')


def project_details(request):
    return render(request, 'project-details.html')


def project_edit(request):
    return render(request, 'project-edit.html')


def project_new(request):
    return render(request, 'project-new.html')


def projects_list(request):
    return render(request, 'projects-list.html')


def projects(request):
    return render(request, 'projects.html')


def rangeslider(request):
    return render(request, 'rangeslider.html')


def rating(request):
    return render(request, 'rating.html')


def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            # Simpan user
            user = form.save()

            # Buat profil pengguna (jika diperlukan)
            UserProfile.objects.create(user=user)

            # Redirect ke halaman sukses atau halaman lain yang diinginkan
            return redirect('login')
    else:
        form = RegistrationForm()

    return render(request, 'register.html', {'form': form})


def scroll(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = CustomUserCreationForm()
    return render(request, 'register.html', {'form': form})


def services(request):
    return render(request, 'services.html')


def settings(request):
    return render(request, 'settings.html')


def sweetalert(request):
    return render(request, 'sweetalert.html')


def switcherpage(request):
    return render(request, 'switcherpage.html')


def table_editable(request):
    return render(request, 'table-editable.html')


def tables(request):
    return render(request, 'tables.html')


def tabs(request):
    return render(request, 'tabs.html')


def tags(request):
    return render(request, 'tags.html')


def task_create(request):
    return render(request, 'task-create.html')


def task_edit(request):
    return render(request, 'task-edit.html')


def tasks_list(request):
    return render(request, 'tasks-list.html')


def terms(request):
    return render(request, 'terms.html')


def thumbnails(request):
    return render(request, 'thumbnails.html')


def ticket_details(request):
    return render(request, 'ticket-details.html')


def timeline(request):
    return render(request, 'timeline.html')


def tooltipandpopover(request):
    return render(request, 'tooltipandpopover.html')


def treeview(request):
    return render(request, 'treeview.html')


def typography(request):
    return render(request, 'typography.html')


def users_list(request):
    return render(request, 'users-list.html')


def width(request):
    return render(request, 'width.html')


def wysiwyag(request):
    return render(request, 'wysiwyag.html')


def wishlist(request):
    return render(request, 'wishlist.html')


def wysiwyag(request):
    return render(request, 'wysiwyag.html')


def write_about_photo_view(request):
    image = WriteAboutThePhoto.objects.get(pk=1)
    return render(request, 'kuis1.html', {'image':image})

from django.shortcuts import render, get_object_or_404
from .models import InteractiveReading

def interactive_session(request):
    return render(request, 'interactivesession.html')

def sample_session(request):
    return render(request, 'samplesession.html')

def readselect_session(request):
    return render(request, 'readselectsession.html')

def interactive_listening(request):
    return render(request, 'interactive_listening.html')

def complete_the_sentence_view(request):
    # Ambil data dari database
    reading_id = 1
    interactive_reading = InteractiveReading.objects.get(interactive_reading_id=reading_id)  # Sesuaikan dengan ID yang benar

    # Proses paragraf menjadi daftar kata
    paragraf = interactive_reading.paragraf.split()
    processed_words = []
    gap_number = 1

    for word in paragraf:
        if word.startswith("[") and word.endswith("]"):
            processed_words.append({
                "is_gap": True,
                "gap_number": gap_number
            })
            gap_number += 1
        else:
            processed_words.append({
                "is_gap": False,
                "word": word
            })

    context = {
        "interactive_reading": interactive_reading,
        "processed_words": processed_words
    }
    return render(request, 'interactive_reading.html', context)

# def interactive_reading_view(request):
#     task_id = 1
#     interactive_reading = get_object_or_404(InteractiveReading, task=task_id)
#     context = {
#         'interactive_reading': interactive_reading,
#     }
#     return render(request, 'interactive_reading.html', context)

    # instructions = Instruction.objects.get(pk=1)
    # image = Image.objects.get(pk=8)
    # return render(request, 'kuis1.html', {'instructions': instructions, 'image': image})
    
# def complete_passage_view(request):
#     reading_id = 16536  # Ganti dengan ID tugas yang sesuai
#     interactive_reading = get_object_or_404(InteractiveReading, interactive_reading_id=reading_id)
#     paragraf_parts = interactive_reading.paragraf.split("[GAP]")
    
#     context = {
#         'interactive_reading': interactive_reading,
#         'paragraf_parts': paragraf_parts,
#     }
#     return render(request, 'completepassage.html', context)

from .models import CompleteThePassage

def complete_the_passage_view(request):
    reading_complete_id = 5
    complete_passage = get_object_or_404(CompleteThePassage, interactive_reading_id=reading_complete_id)  

    if request.method == 'POST':
        selected_option = request.POST.get('option')
        # Simpan atau proses jawaban yang dipilih
        # Misalnya simpan ke database atau cek jawaban benar/salah

        return redirect('highlightreading')  # Redirect ke halaman berikutnya atau ke halaman yang sama

    return render(request, 'completethepassage.html', {'complete_passage': complete_passage})


from django.http import JsonResponse

# def check_answer(request):
#     if request.method == 'POST':
#         selected_option = request.POST.get('selected_option')
#         task_id = request.POST.get('task_id')
#         interactive_reading = get_object_or_404(InteractiveReading, task=task_id)

#         correct_option = interactive_reading.sentence_options.filter(is_correct=True).first()
        
#         if correct_option and selected_option == correct_option.option_text:
#             return JsonResponse({'result': 'correct'})
#         else:
#             return JsonResponse({'result': 'incorrect'})
#     return JsonResponse({'result': 'error'})

from .models import InteractiveReading

def title_passage_view(request):
    reading_id = 5  # Ganti dengan ID tugas yang sesuai
    try:
        interactive_reading = InteractiveReading.objects.get(interactive_reading_id=reading_id)
        passages = CompleteThePassage.objects.filter(interactive_reading=interactive_reading)
        paragraf_parts = interactive_reading.paragraf.split('\n')

        context = {
            'interactive_reading': interactive_reading,
            'passages': passages,
            'paragraf_parts': paragraf_parts,
        }
    except InteractiveReading.DoesNotExist:
        context = {
            'interactive_reading': None
        }

    return render(request, 'titlepassage.html', context)

# from .models import IdentifyIdea

def identify_idea_view(request):
    reading_id = 4 # Ganti dengan ID tugas yang sesuai
    interactive_reading = get_object_or_404(InteractiveReading, interactive_reading_id=reading_id)
    passages = CompleteThePassage.objects.filter(interactive_reading=interactive_reading)
    
    paragraf_parts = interactive_reading.paragraf.split('\n')

    context = {
        'interactive_reading': interactive_reading,
        'passages': passages,
        'paragraf_parts': paragraf_parts,
    }
    return render(request, 'identifyidea.html', context)

from django.http import JsonResponse
from .models import InteractiveReading, HighlightAnswer

def highlight_reading_view(request):
    reading_id = 3  # Ganti dengan logika untuk mendapatkan ID tugas yang sesuai
    interactive_reading = get_object_or_404(InteractiveReading, interactive_reading_id=reading_id)
    
    paragraphs = interactive_reading.paragraf.split('\n')

    if request.method == 'POST':
        highlighted_text = request.POST.get('highlighted_text')
        correct_answer = HighlightAnswer.objects.filter(highlight_reading=interactive_reading, is_correct=True).first()
        
        if correct_answer and highlighted_text.strip() == correct_answer.highlighted_text.strip():
            return JsonResponse({'correct': True})
        else:
            return JsonResponse({'correct': False})
    
    context = {
        'interactive_reading': interactive_reading,
        'paragraphs': paragraphs,
    }
    return render(request, 'highlightreading.html', context)



def kuis2(request):
    return render(request, 'kuis2.html')
    # instructions = Instruction.objects.get(pk=2)
    # return render(request, 'kuis2.html', {'instructions': instructions})
def kuis3prepare (request): 
    instructions = Instruction.objects.get(pk=1)
    image = Image.objects.get(pk=8)
    return render(request, 'kuis1.html', {'instructions': instructions, 'image': image})


def kuis3prepare(request):
    instructions = Instruction.objects.get(pk=6)
    image = SpeakAboutThePhoto.objects.get(pk=1)
    return render(request, 'kuis3prepare.html', {'instructions': instructions, 'image': image})
def kuis3 (request): 
    return render(request, 'kuis3.html')
    # instructions = Instruction.objects.get(pk=3)
    # image = SpeakAboutThePhoto.objects.get(pk=1)
    # return render(request, 'kuis3.html', {'instructions': instructions, 'image': image})
# def kuis4prepare (request): 


def kuis4prepare(request):
    instructions = Instruction.objects.get(pk=7)
    audio = Audio.objects.get(pk=1)
    return render(request, 'kuis4prepare.html', {'instructions': instructions, 'audio': audio})


def kuis5prepare(request):
    instructions = Instruction.objects.get(pk=7)
    return render(request, 'kuis5prepare.html', {'instructions': instructions})

def summarize_the_conversation_view(request):
    return render(request, 'kuis2.html')
def speak_about_photo_prepare_view (request): 
    satp = SpeakAboutThePhoto.objects.get(pk=1)
    return render(request, 'kuis3prepare.html', {'image': satp})
def speak_about_photo_view (request):
    satp = SpeakAboutThePhoto.objects.get(pk=1)
    return render(request, 'kuis3.html', {'image': satp, 'sample': satp})
def listen_then_speak_prepare_view (request): 
    lts = ListenThenSpeak.objects.get(pk=1)
    return render(request, 'kuis4prepare.html', {'audio': lts})
def listen_then_speak_view (request): 
    lts = ListenThenSpeak.objects.get(pk=1)
    return render(request, 'kuis4.html', {'sample': lts})
def read_then_speak_prepare_view (request):
    rts = ReadThenSpeak.objects.get(pk=2)
    return render(request, 'kuis5prepare.html', {'topics': rts, 'list': rts})
def read_then_speak_view (request):
    rts = ReadThenSpeak.objects.get(pk=2)
    return render(request, 'kuis5.html', {'topics': rts, 'list': rts, 'sample': rts})
def speaking_sample_prepare_view (request):
    ss = SpeakingSample.objects.get(pk=1)
    return render(request, 'kuis6prepare.html', {'topics': ss})
def speaking_sample_view (request):
    ss = SpeakingSample.objects.get(pk=1)
    return render(request, 'kuis6.html', {'topics': ss, 'sample': ss})
def writing_sample_view (request): 
    ws = WritingSample.objects.get(pk=1)
    return render(request, 'kuis9.html', {'topics': ws})

from .models import InteractiveWriting
 
def interactive_writing(request):
    iw = InteractiveWriting.objects.get(pk=1)
    return render(request, 'interactive_writing.html', {'topic1': iw, 'topic2': iw})

from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.shortcuts import render, redirect
from django.urls import reverse
from .models import ReadAndSelect

def read_aloud_view(request):
    questions = ReadAloud.objects.all().order_by('read_aloud_id')
    paginator = Paginator(questions, 1)

    # Reset page number if 'reset' parameter is in GET request
    if 'reset' in request.GET:
        request.session['page'] = 1

    # Get page number from session or start from the first page
    page_number = request.session.get('page', 1)

    try:
        questions_page = paginator.page(page_number)
    except PageNotAnInteger:
        questions_page = paginator.page(1)
    except EmptyPage:
        return redirect('app:read_and_complete')  # Redirect to the next view if no more questions

    if request.method == 'POST':
        # Handle the form submission logic if needed
        next_page_number = questions_page.next_page_number() if questions_page.has_next() else None

        if next_page_number:
            request.session['page'] = next_page_number
            return redirect('app:read_aloud_view')
        else:
            return redirect('app:read_and_complete')  # Redirect to the next view if no more questions

    request.session['page'] = page_number

    context = {
        'questions_page': questions_page,
    }

    return render(request, 'kuis10.html', context)


def listen_and_type_view(request):
    questions = ListenAndType.objects.all().order_by('listen_and_type_id')  # Mengurutkan berdasarkan 'listen_and_type_id'
    print(f"Total questions: {questions.count()}")  # Debugging line

    paginator = Paginator(questions, 1)

    if 'reset' in request.GET:
        request.session['page'] = 1

    page_number = request.session.get('page', 1)
    try:
        questions_page = paginator.page(page_number)
        print(f"Page number: {page_number}, Questions on page: {questions_page.object_list.count()}")  # Debugging line
    except PageNotAnInteger:
        questions_page = paginator.page(1)
    except EmptyPage:
        request.session['page'] = 1
        return redirect('app:listen_and_type_view')  # Mengarahkan kembali ke halaman pertama jika halaman kosong

    if request.method == 'POST':
        if 'answer' in request.POST:
            answer = request.POST.get('answer')
            next_page_number = questions_page.next_page_number() if questions_page.has_next() else None
            if next_page_number:
                request.session['page'] = next_page_number
                return redirect('app:listen_and_type_view')
            else:
                return redirect('app:read_aloud_view')

    context = {
        'questions_page': questions_page,
    }

    return render(request, 'kuis8.html', context)


def read_and_select_view(request):
    questions_read = ReadAndSelect.objects.all().order_by('read_and_select_id') 
    paginator = Paginator(questions_read, 1)

    # Reset page number if 'reset' parameter is in GET request
    if 'reset' in request.GET:
        request.session['page'] = 1

    # Get page number from session or start from the first page
    page_number = request.session.get('page', 1)

    try:
        questions_page = paginator.page(page_number)
    except PageNotAnInteger:
        questions_page = paginator.page(1)
    except EmptyPage:
        return redirect('app:find_session')  # If no more questions, proceed to listen_and_type

    if request.method == 'POST':
        if 'answer' in request.POST:
            # Save user's answer if needed
            answer = request.POST.get('answer')
            # Logic to save answer (if needed)

            # Determine the next page
            next_page_number = questions_page.next_page_number() if questions_page.has_next() else None

            if next_page_number:
                request.session['page'] = next_page_number
                return redirect('app:read_and_select_view')
            else:
                return redirect('app:find_session')  # If no more questions, proceed to listen_and_type

    # Save the page number in the session
    request.session['page'] = page_number

    context = {
        'questions_page': questions_page,
    }

    return render(request, 'kuis7.html', context)








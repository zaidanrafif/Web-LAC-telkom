from django.core.management.base import BaseCommand
from django_seed import Seed
from yourapp.models import (
    User, Practice, Test, Question, ReadAndSelect, ReadAndComplete,
    FillInTheBlankQuestion, ListenAndType, InteractiveReading, 
    GapWord, GapOptionWord, GapOptionSentence, CompleteThePassage,
    HighlightAnswer, ReadAloud, SpeakAboutThePhoto, ReadThenSpeak,
    ListenThenSpeak, SpeakingSample
)
import random
from datetime import timedelta

class Command(BaseCommand):
    help = 'Seed database with dummy data'

    def handle(self, *args, **kwargs):
        seeder = Seed.seeder()

        # Seed for User model
        seeder.add_entity(User, 10, {
            'username': lambda x: seeder.faker.user_name(),
            'email': lambda x: seeder.faker.email(),
            'password': 'password123',
        })

        # Seed for Practice model
        seeder.add_entity(Practice, 10, {
            'user': lambda x: User.objects.order_by('?').first(),
            'tanggal': lambda x: seeder.faker.date_between(start_date="-1y", end_date="today"),
            'durasi': lambda x: timedelta(seconds=random.randint(300, 7200)),
        })

        # Seed for Test model
        seeder.add_entity(Test, 10, {
            'user': lambda x: User.objects.order_by('?').first(),
            'tanggal': lambda x: seeder.faker.date_between(start_date="-1y", end_date="today"),
            'durasi': lambda x: timedelta(seconds=random.randint(300, 7200)),
        })

        # Seed for InteractiveReading model
        seeder.add_entity(InteractiveReading, 10, {
            'task': lambda x: random.randint(1, 10),
            'paragraf': lambda x: seeder.faker.text(),
            'soal': lambda x: seeder.faker.sentence(),
            'question_type': lambda x: random.choice(['type1', 'type2']),
            'gap_number': lambda x: random.randint(1, 5),
        })

        inserted_pks = seeder.execute()

        # Seed related models
        interactive_readings = InteractiveReading.objects.all()
        for ir in interactive_readings:
            seeder.add_entity(GapWord, 3, {
                'interactive_reading': ir,
                'gap_number': lambda x: random.randint(1, ir.gap_number),
            })
            seeder.add_entity(GapOptionSentence, 3, {
                'interactive_reading': ir,
                'option_text': lambda x: seeder.faker.sentence(),
                'is_correct': lambda x: random.choice([True, False]),
            })
            seeder.add_entity(CompleteThePassage, 1, {
                'interactive_reading': ir,
                'text_before_blank': lambda x: seeder.faker.sentence(),
                'text_after_blank': lambda x: seeder.faker.sentence(),
                'a1': lambda x: seeder.faker.word(),
                'a2': lambda x: seeder.faker.word(),
                'a3': lambda x: seeder.faker.word(),
                'a4': lambda x: seeder.faker.word(),
                'correct_option': lambda x: random.choice(['a1', 'a2', 'a3', 'a4']),
            })
            seeder.add_entity(HighlightAnswer, 2, {
                'highlight_reading': ir,
                'highlighted_text': lambda x: seeder.faker.sentence(),
                'is_correct': lambda x: random.choice([True, False]),
            })

        seeder.execute()

        gap_words = GapWord.objects.all()
        for gw in gap_words:
            seeder.add_entity(GapOptionWord, 4, {
                'gap': gw,
                'option_text': lambda x: seeder.faker.word(),
                'is_correct': lambda x: random.choice([True, False]),
            })

        seeder.execute()

        self.stdout.write(self.style.SUCCESS('Database seeding complete'))

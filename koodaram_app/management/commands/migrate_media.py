from pathlib import Path
from django.conf import settings
from django.core.files import File
from django.core.files.storage import default_storage
from django.core.management.base import BaseCommand
from koodaram_app.models import CampingPackage, GalleryImage, Activity, Blog, Testimonial

TARGETS = [
    (CampingPackage, 'main_image'),
    (GalleryImage, 'image'),
    (Activity, 'image'),
    (Blog, 'image'),
    (Testimonial, 'image'),
]


class Command(BaseCommand):
    help = "Upload existing local media files to Cloudinary"

    def add_arguments(self, parser):
        parser.add_argument('--dry-run', action='store_true',
                            help="Only check files, do not upload")

    def handle(self, *args, **opts):
        dry = opts['dry_run']
        ok = missing = 0

        for model, field in TARGETS:
            for obj in model.objects.all():
                f = getattr(obj, field)
                if not f:
                    continue

                local = Path(settings.MEDIA_ROOT) / f.name
                if not local.exists():
                    missing += 1
                    self.stdout.write(f"MISSING  {model.__name__} #{obj.pk}: {f.name}")
                    continue

                if dry:
                    ok += 1
                    self.stdout.write(f"FOUND    {model.__name__} #{obj.pk}: {f.name}")
                    continue

                with open(local, 'rb') as fh:
                    new_name = default_storage.save(f.name, File(fh))
                model.objects.filter(pk=obj.pk).update(**{field: new_name})
                ok += 1
                self.stdout.write(f"OK       {model.__name__} #{obj.pk}: {new_name}")

        self.stdout.write(f"\nDone. Processed: {ok}, Missing: {missing}")
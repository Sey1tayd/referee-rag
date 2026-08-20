from django.conf import settings
from django.core.management.base import BaseCommand

from rag import es_index


class Command(BaseCommand):
    help = "OpenSearch indeksini olustur (Turkce analyzer + knn_vector)."

    def add_arguments(self, parser):
        parser.add_argument("--recreate", action="store_true", help="Var olan indeksi sil ve yeniden olustur.")

    def handle(self, *args, **opts):
        if not es_index.ping():
            raise SystemExit(
                f"Arama kumesine ulasilamadi: {settings.ES['url']}\n"
                "  docker compose up -d opensearch"
            )
        status = es_index.create_index(recreate=opts["recreate"])
        name = es_index.index_name()
        if status == "created":
            self.stdout.write(self.style.SUCCESS(f"Index '{name}' olusturuldu."))
        else:
            self.stdout.write(f"Index '{name}' zaten var. (Yeniden olusturmak icin --recreate)")

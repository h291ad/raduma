from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("products", "0004_distribution_and_versions"),
    ]

    operations = [
        migrations.AddField(
            model_name="article",
            name="badge",
            field=models.CharField(
                blank=True,
                default="",
                help_text="Optional label shown above the article title (e.g. 'Overview', 'Note').",
                max_length=100,
            ),
            preserve_default=False,
        ),
    ]

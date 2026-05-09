from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('issues', '0001_initial'),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            state_operations=[
                migrations.RenameModel(
                    old_name='Reporter',
                    new_name='ReporterModel',
                ),
                migrations.AlterModelTable(
                    name='ReporterModel',
                    table='issues_reporter',
                ),
                migrations.RenameModel(
                    old_name='Issue',
                    new_name='IssueModel',
                ),
                migrations.AlterModelTable(
                    name='IssueModel',
                    table='issues_issue',
                ),
            ],
            database_operations=[],
        ),
    ]

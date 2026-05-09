import json
from pathlib import Path

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .models import CriticalIssue, Issue, LowPriorityIssue, Reporter


BASE_DIR = Path(__file__).resolve().parent.parent
REPORTERS_FILE = BASE_DIR / 'reporters.json'
ISSUES_FILE = BASE_DIR / 'issues.json'


def read_json_file(file_path):
    if not file_path.exists():
        return []

    with open(file_path, 'r') as file:
        return json.load(file)


def write_json_file(file_path, data):
    with open(file_path, 'w') as file:
        json.dump(data, file, indent=4)


def get_request_data(request):
    try:
        return json.loads(request.body)
    except json.JSONDecodeError:
        raise ValueError('Invalid JSON')


def id_exists(records, record_id):
    for record in records:
        if record['id'] == record_id:
            return True
    return False


@csrf_exempt
def reporters(request):
    if request.method == 'POST':
        try:
            data = get_request_data(request)

            reporter = Reporter(
                id=int(data['id']),
                name=data['name'],
                email=data['email'],
                team=data['team'],
            )
            reporter.validate()

            reporters_data = read_json_file(REPORTERS_FILE)

            if id_exists(reporters_data, reporter.id):
                return JsonResponse({'error': 'Reporter ID already exists'}, status=400)

            reporter_data = reporter.to_dict()
            reporters_data.append(reporter_data)
            write_json_file(REPORTERS_FILE, reporters_data)

            return JsonResponse(reporter_data, status=201)

        except KeyError as error:
            return JsonResponse({'error': f'Missing field: {error.args[0]}'}, status=400)
        except ValueError as error:
            return JsonResponse({'error': str(error)}, status=400)

    if request.method == 'GET':
        reporters_data = read_json_file(REPORTERS_FILE)
        reporter_id = request.GET.get('id')

        if reporter_id:
            try:
                reporter_id = int(reporter_id)
            except ValueError:
                return JsonResponse({'error': 'Invalid reporter ID'}, status=400)

            for reporter in reporters_data:
                if reporter['id'] == reporter_id:
                    return JsonResponse(reporter, status=200)

            return JsonResponse({'error': 'Reporter not found'}, status=404)

        return JsonResponse(reporters_data, safe=False, status=200)

    return JsonResponse({'error': 'Method not allowed'}, status=405)


@csrf_exempt
def issues(request):
    if request.method == 'POST':
        try:
            data = get_request_data(request)

            issue_class = Issue

            if data['priority'] == 'critical':
                issue_class = CriticalIssue
            elif data['priority'] == 'low':
                issue_class = LowPriorityIssue

            issue = issue_class(
                id=int(data['id']),
                title=data['title'],
                description=data['description'],
                status=data['status'],
                priority=data['priority'],
                reporter_id=int(data['reporter_id']),
            )
            issue.validate()

            reporters_data = read_json_file(REPORTERS_FILE)

            if not id_exists(reporters_data, issue.reporter_id):
                return JsonResponse({'error': 'Reporter not found'}, status=404)

            issues_data = read_json_file(ISSUES_FILE)

            if id_exists(issues_data, issue.id):
                return JsonResponse({'error': 'Issue ID already exists'}, status=400)

            issue_data = issue.to_dict()
            issues_data.append(issue_data)
            write_json_file(ISSUES_FILE, issues_data)

            response_data = issue.to_dict()
            response_data['message'] = issue.describe()

            return JsonResponse(response_data, status=201)

        except KeyError as error:
            return JsonResponse({'error': f'Missing field: {error.args[0]}'}, status=400)
        except ValueError as error:
            return JsonResponse({'error': str(error)}, status=400)

    if request.method == 'GET':
        issues_data = read_json_file(ISSUES_FILE)
        issue_id = request.GET.get('id')
        status = request.GET.get('status')

        if issue_id:
            try:
                issue_id = int(issue_id)
            except ValueError:
                return JsonResponse({'error': 'Invalid issue ID'}, status=400)

            for issue in issues_data:
                if issue['id'] == issue_id:
                    return JsonResponse(issue, status=200)

            return JsonResponse({'error': 'Issue not found'}, status=404)

        if status:
            filtered_issues = [
                issue
                for issue in issues_data
                if issue['status'] == status
            ]
            return JsonResponse(filtered_issues, safe=False, status=200)

        return JsonResponse(issues_data, safe=False, status=200)

    return JsonResponse({'error': 'Method not allowed'}, status=405)

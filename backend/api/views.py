from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Claim
import json


@csrf_exempt
def upload_claim(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body.decode('utf-8'))

            name = data.get('name')
            amount = data.get('amount')

            if not name or amount is None:
                return JsonResponse({'error': 'Missing data'}, status=400)

            claim = Claim.objects.create(
                name=name,
                amount=float(amount)
            )

            return JsonResponse({
                'message': 'Claim uploaded',
                'id': claim.id
            })

        except Exception as e:
            print("ERROR:", e)  # 👈 VERY IMPORTANT (check terminal)
            return JsonResponse({'error': str(e)}, status=500)

    return JsonResponse({'error': 'Only POST allowed'}, status=405)


def get_prediction(request, id):
    try:
        claim = Claim.objects.get(id=id)

        if claim.amount > 5000:
            claim.status = 'Rejected'
        else:
            claim.status = 'Approved'

        claim.save()

        return JsonResponse({'status': claim.status})

    except Claim.DoesNotExist:
        return JsonResponse({'error': 'Claim not found'}, status=404)
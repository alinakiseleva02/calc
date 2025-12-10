from django.shortcuts import render, redirect
from .models import Calculation

def calculator_view(request):
    result = None
    number1 = ''
    number2 = ''
    error = None
    
    if request.method == 'POST':
        number1 = request.POST.get('number1', '')
        number2 = request.POST.get('number2', '')
        operation = request.POST.get('operation', '')
        
        if number1 and number2 and operation:
            try:
                num1 = float(number1)
                num2 = float(number2)
                
                if operation == '+':
                    result = num1 + num2
                elif operation == '-':
                    result = num1 - num2
                elif operation == '*':
                    result = num1 * num2
                elif operation == '/':
                    if num2 != 0:
                        result = num1 / num2
                    else:
                        error = "Деление на ноль невозможно"
                else:
                    error = "Неизвестная операция"
                
                if result is not None and error is None:
                    Calculation.objects.create(
                        number1=num1,
                        number2=num2,
                        operation=operation,
                        result=result
                    )
                    
                    if result.is_integer():
                        number1 = str(int(result))
                    else:
                        number1 = str(result)
                    
            except ValueError:
                error = "Пожалуйста, введите корректные числа"
            except Exception as e:
                error = f"Произошла ошибка: {str(e)}"
        else:
            error = "Пожалуйста, заполните все поля и выберите операцию"
    
    history = Calculation.objects.all().order_by('-created_at')[:5]
    
    context = {
        'result': int(result) if result is not None and result.is_integer() else result,
        'number1': number1,
        'number2': number2,
        'error': error,
        'history': history,
    }
    
    return render(request, 'someapp/calculator.html', context)

def clear_history(request):
    if request.method == 'POST':
        Calculation.objects.all().delete()
    return redirect('calculator')  
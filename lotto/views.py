import random
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Ticket, Draw

@login_required(login_url='/admin/login/?next=/buy/')
def buy_ticket(request):
    error_message = None

    if request.method == 'POST':
        buy_type = request.POST.get('buy_type')
        
        if buy_type == 'auto':
            auto_numbers = sorted(random.sample(range(1, 46), 6))
            Ticket.objects.create(user=request.user, numbers=auto_numbers, is_auto=True)
            return redirect('lotto:buy_ticket')
            
        elif buy_type == 'manual':
            try:
                manual_numbers = [
                    int(request.POST.get('num1')), int(request.POST.get('num2')),
                    int(request.POST.get('num3')), int(request.POST.get('num4')),
                    int(request.POST.get('num5')), int(request.POST.get('num6'))
                ]
                
                if len(set(manual_numbers)) == 6 and all(1 <= n <= 45 for n in manual_numbers):
                    manual_numbers = sorted(manual_numbers)
                    Ticket.objects.create(user=request.user, numbers=manual_numbers, is_auto=False)
                    return redirect('lotto:buy_ticket')
                else:
                    error_message = "1~45 사이의 중복되지 않는 숫자 6개를 입력해야 합니다."
            except (ValueError, TypeError):
                error_message = "모든 칸에 올바른 숫자를 입력해 주세요."

    # ----- 여기서부터 당첨 확인 로직 추가 -----
    my_tickets = Ticket.objects.filter(user=request.user).order_by('-purchased_at')
    
    for ticket in my_tickets:
        if ticket.draw:  # 추첨이 완료된 티켓이라면
            # 파이썬의 set(집합)을 이용해 교집합(맞춘 번호) 개수를 구합니다.
            win_nums = set(ticket.draw.numbers)
            my_nums = set(ticket.numbers)
            match_count = len(win_nums & my_nums)
            
            # 등수 판별 알고리즘
            if match_count == 6:
                ticket.rank = "🥇 1등"
            elif match_count == 5 and ticket.draw.bonus_number in my_nums:
                ticket.rank = "🥈 2등"
            elif match_count == 5:
                ticket.rank = "🥉 3등"
            elif match_count == 4:
                ticket.rank = "4등"
            elif match_count == 3:
                ticket.rank = "5등"
            else:
                ticket.rank = "꽝 (낙첨)"
        else:
            # 아직 추첨 전인 티켓
            ticket.rank = "⏳ 추첨 대기중"

    return render(request, 'lotto/buy.html', {'my_tickets': my_tickets, 'error_message': error_message})


@login_required(login_url='/admin/login/')
def draw_view(request):
    if not request.user.is_superuser:
        return redirect('lotto:buy_ticket')
        
    if request.method == 'POST':
        drawn_numbers = random.sample(range(1, 46), 7)
        win_numbers = sorted(drawn_numbers[:6])
        bonus_number = drawn_numbers[6]
        
        last_draw = Draw.objects.order_by('-draw_no').first()
        next_draw_no = last_draw.draw_no + 1 if last_draw else 1
        
        new_draw = Draw.objects.create(draw_no=next_draw_no, numbers=win_numbers, bonus_number=bonus_number)
        
        # 아직 추첨 회차가 없는 티켓들을 이번 회차로 묶음
        Ticket.objects.filter(draw__isnull=True).update(draw=new_draw)
        
        return redirect('lotto:draw_view')
        
    draws = Draw.objects.order_by('-draw_no')
    return render(request, 'lotto/draw.html', {'draws': draws})
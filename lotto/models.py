from django.db import models
from django.contrib.auth.models import User

# 1. 회차별 로또 추첨 결과 저장용 테이블
class Draw(models.Model):
    draw_no = models.IntegerField(unique=True, verbose_name="회차")
    numbers = models.JSONField(verbose_name="당첨번호 (6개)") 
    bonus_number = models.IntegerField(verbose_name="보너스 번호")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="추첨일시")

    def __str__(self):
        return f"{self.draw_no}회차 당첨결과"

# 2. 사용자가 구매한 로또 티켓 테이블
class Ticket(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="구매자")
    numbers = models.JSONField(verbose_name="선택한 번호 (6개)")
    is_auto = models.BooleanField(default=True, verbose_name="자동 구매 여부")
    purchased_at = models.DateTimeField(auto_now_add=True, verbose_name="구매일시")
    
    # 어떤 회차의 로또인지 연결 (추첨 전이면 비어있음)
    draw = models.ForeignKey(Draw, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="해당 회차")
    
    def __str__(self):
        buy_type = "자동" if self.is_auto else "수동"
        return f"{self.user.username} - {self.numbers} ({buy_type})"
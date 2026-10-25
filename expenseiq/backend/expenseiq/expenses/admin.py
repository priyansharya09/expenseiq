from django.contrib import admin

from .models import (
    Category, Transaction, Contact, DebtRecord, Budget, RecurringTransaction,
    UserProfile, SplitGroup, GroupMember, GroupExpense, ExpenseShare,
    PasswordResetOTP,
)


@admin.register(PasswordResetOTP)
class PasswordResetOTPAdmin(admin.ModelAdmin):
    list_display = ('user', 'code', 'is_used', 'created_at')
    list_filter = ('is_used',)
    search_fields = ('user__username', 'user__email')


# Register the rest with default admin for quick inspection.
for _model in (
    Category, Transaction, Contact, DebtRecord, Budget, RecurringTransaction,
    UserProfile, SplitGroup, GroupMember, GroupExpense, ExpenseShare,
):
    try:
        admin.site.register(_model)
    except admin.sites.AlreadyRegistered:
        pass

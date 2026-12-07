document.addEventListener('DOMContentLoaded', () => {
    // 1. Ocultar automáticamente los mensajes de alerta después de 4 segundos
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach((alert) => {
        setTimeout(() => {
            alert.style.transition = 'opacity 0.5s ease';
            alert.style.opacity = '0';
            setTimeout(() => alert.remove(), 500);
        }, 4000);
    });

    // 2. Confirmación antes de eliminar un producto del carrito
    const deleteButtons = document.querySelectorAll('.btn-danger');
    deleteButtons.forEach((btn) => {
        btn.addEventListener('click', (e) => {
            if (!confirm('¿Deseas quitar este celular del carrito?')) {
                e.preventDefault();
            }
        });
    });

    // 3. Evitar doble envío al confirmar pedido
    const checkoutForm = document.querySelector('.checkout-form');
    if (checkoutForm) {
        checkoutForm.addEventListener('submit', () => {
            const submitBtn = checkoutForm.querySelector('button[type="submit"]');
            if (submitBtn) {
                submitBtn.disabled = true;
                submitBtn.textContent = 'Procesando pedido...';
            }
        });
    }
});
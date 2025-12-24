/* ===== ملف التصميم المحسن ===== */
/* تصميم أخضر/أسود بدون التأثير على التصميم الأصلي */

.enhanced-theme {
    /* الخلفية */
    background: linear-gradient(135deg, #0a0a0a 0%, #1a1a1a 100%) !important;
    
    /* النصوص */
    color: #00ff88 !important;
    
    /* العناوين */
    h1, h2, h3 {
        color: #00ff88 !important;
        border-bottom: 2px solid #00ff88;
        padding-bottom: 8px;
        margin-bottom: 15px !important;
    }
    
    /* الأزرار */
    .enhanced-btn {
        background: linear-gradient(45deg, #006600, #00aa00) !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 6px !important;
        font-weight: bold !important;
        padding: 10px 20px !important;
        transition: all 0.3s ease !important;
    }
    
    .enhanced-btn:hover {
        background: linear-gradient(45deg, #00aa00, #00ff00) !important;
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0, 255, 0, 0.3);
    }
    
    /* الكروت */
    .enhanced-card {
        background: rgba(0, 40, 0, 0.7) !important;
        border: 1px solid #00aa00 !important;
        border-radius: 10px !important;
        padding: 15px !important;
        margin: 10px 0 !important;
    }
    
    /* الجداول */
    .enhanced-table {
        background: rgba(0, 20, 0, 0.8) !important;
        border: 1px solid #008800 !important;
        border-radius: 8px !important;
    }
    
    /* المدخلات */
    .enhanced-input {
        background: #002200 !important;
        color: #00ff00 !important;
        border: 1px solid #008800 !important;
        border-radius: 4px !important;
    }
}

/* تأثيرات خاصة */
@keyframes enhanced-glow {
    0% { box-shadow: 0 0 5px #00ff00; }
    50% { box-shadow: 0 0 15px #00ff00; }
    100% { box-shadow: 0 0 5px #00ff00; }
}

.enhanced-glow {
    animation: enhanced-glow 2s infinite;
}

/**
 * SDD 页面 - 侧边栏悬浮（v8 最终版：克隆体 + 滚动条宽度补偿）
 *
 * 核心思路：
 * - 原始 #sdd-sidebar-qr 永远不移动，保持布局零干扰
 * - 滚过触发点后，创建克隆体 clone 挂载到 body
 * - 克隆体 position:fixed，left 值补偿滚动条宽度（关键！）
 * - 滚回顶部后销毁克隆体
 *
 * 位移根因：position:fixed 不受滚动条影响，
 *          但页面内容在滚动条出现时会被向左挤压 ~15px
 *          解决：捕获时检测并补偿滚动条宽度 sb
 *
 * WP Code → JavaScript Snippet → Site Wide Footer
 */
(function() {
    var sidebar = document.getElementById('sdd-sidebar-qr');
    if (!sidebar) return;
    if (sidebar.dataset.sddStickyV8) return;
    sidebar.dataset.sddStickyV8 = 'true';

    var clone = null;
    var isActive = false;
    var triggerPoint = 0;

    function measureTrigger() {
        triggerPoint = sidebar.getBoundingClientRect().top + window.pageYOffset;
    }

    function activate() {
        if (isActive) return;

        // 创建克隆体
        clone = sidebar.cloneNode(true);
        clone.removeAttribute('id');
        clone.className += ' sdd-floating';

        // 获取原始位置 + 滚动条宽度补偿（关键修复！）
        var r = sidebar.getBoundingClientRect();
        var scrollbarWidth = window.innerWidth - document.documentElement.clientWidth;

        // fixed 定位，left 补偿滚动条
        clone.style.cssText =
            'position: fixed !important;' +
            'top: 20px;' +
            'left: ' + (r.left + scrollbarWidth / 2) + 'px;' +
            'width: ' + r.width + 'px;' +
            'z-index: 999;' +
            'margin: 0;' +
            'padding: 0;' +
            'box-sizing: border-box;';

        // 原元素完全不动，只做叠加显示
        document.body.appendChild(clone);
        isActive = true;
    }

    function deactivate() {
        if (!isActive) return;
        if (clone && clone.parentNode) clone.parentNode.removeChild(clone);
        clone = null;
        isActive = false;
    }

    function onScroll() {
        var scrollTop = window.pageYOffset || document.documentElement.scrollTop || 0;
        var isMobile = window.innerWidth <= 768;

        if (!triggerPoint) measureTrigger();

        if (scrollTop > triggerPoint && !isMobile && !isActive) {
            activate();
        } else if ((scrollTop <= triggerPoint || isMobile) && isActive) {
            deactivate();
        }
    }

    // RAF 节流
    var ticking = false;
    window.addEventListener('scroll', function() {
        if (!ticking) { requestAnimationFrame(function() { onScroll(); ticking = false; }); ticking = true; }
    }, { passive: true });

    // resize 时重置
    window.addEventListener('resize', function() { deactivate(); triggerPoint = 0; onScroll(); });

    onScroll();
})();

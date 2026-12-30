<script setup>
import { Building2 } from 'lucide-vue-next'
</script>
<template>
    <header class="header">
        <div class="header-logo">
            <Building2 :size="28" :stroke-width="2.2" />
            <span>HỆ THỐNG ĐẶT PHÒNG HỌP ONLINE</span>
        </div>

        <nav class="header-nav">
            <a href="/">Trang chủ</a>
            <a href="/rooms">Phòng họp</a>
            <a href="/register">Đăng ký</a>
            <a href="/login">Đăng nhập</a>
        </nav>
    </header>
</template>
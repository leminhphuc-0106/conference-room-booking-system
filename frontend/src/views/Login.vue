<script setup>
import AuthLayout from '../components/auth/AuthLayout.vue'
</script>

<template>
    <AuthLayout
        title="Welcome Back"
        description="Đăng nhập để tiếp tục sử dụng hệ thống"
    >
        <form>
            <div class="form-group">
                <label>Email</label>
                <input type="email" placeholder="Nhập email" />
            </div>

            <div class="form-group">
                <label>Password</label>
                <input type="password" placeholder="Nhập mật khẩu" />
            </div>

            <button type="submit" class="btn btn-primary">
                Đăng nhập
            </button>
        </form>

        <template #footer>
            Chưa có tài khoản?
            <router-link to="/register">
                Đăng ký ngay
            </router-link>
        </template>
    </AuthLayout>
</template>
<script setup>
import AuthLayout from '../components/auth/AuthLayout.vue'
</script>

<template>
    <AuthLayout
        title="Create Account"
        description="Tạo tài khoản để đặt phòng họp"
    >
        <form>
            <div class="form-group">
                <label>Full Name</label>
                <input type="text" placeholder="Nhập họ tên" />
            </div>

            <div class="form-group">
                <label>Email</label>
                <input type="email" placeholder="Nhập email" />
            </div>

            <div class="form-group">
                <label>Password</label>
                <input type="password" placeholder="Nhập mật khẩu" />
            </div>

            <div class="form-group">
                <label>Confirm Password</label>
                <input type="password" placeholder="Xác nhận mật khẩu" />
            </div>

            <button type="submit" class="btn btn-primary">
                Đăng ký
            </button>
        </form>

        <template #footer>
            Đã có tài khoản?
            <router-link to="/login">
                Đăng nhập
            </router-link>
        </template>
    </AuthLayout>
</template>
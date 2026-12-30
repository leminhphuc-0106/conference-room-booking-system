
<script setup>
defineProps({
    title: String,
    description: String
})
</script>

<template>
    <div class="auth-page">
        <div class="auth-card">

            <div class="auth-header">
                <h1 class="auth-logo">Meeting Room</h1>

                <h2>{{ title }}</h2>
                <p>{{ description }}</p>
            </div>

            <div class="auth-content">
                <slot />
            </div>

            <div class="auth-footer">
                <slot name="footer" />
            </div>

        </div>
    </div>
</template>

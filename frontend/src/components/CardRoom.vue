<script setup>
defineProps({
    roomName: String,
    capacity: Number
})
</script>

<template>
    <div class="card-room">
        <h3 class="card-room-title">{{ roomName }}</h3>

        <p class="card-room-info">
            Phòng họp tiêu chuẩn
        </p>

        <p class="card-room-capacity">
            Sức chứa: {{ capacity }} người
        </p>

        <div class="card-room-footer">
            <span>Đang trống</span>
            <button class="btn btn-primary">
                Đặt phòng
            </button>
        </div>
    </div>
</template>
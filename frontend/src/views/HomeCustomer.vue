<script setup>
    import { ref, onMounted } from "vue";
    import Header from "../components/Header.vue";
    import CardRoom from "../components/CardRoom.vue";
    import roomService from "@/services/room.service";

    // Danh sách phòng họp
    const rooms = ref([]);
    // Trạng thái loading
    const loading = ref(false);
    // Thông báo lỗi
    const errorMessage = ref("");

    // Lấy danh sách phòng từ API
    const fetchRooms = async () => {
        try {
            loading.value = true;
            errorMessage.value = "";

        const response = await roomService.getAll();

        rooms.value = Array.isArray(response.data)
            ? response.data
            : [];
        } catch (error) {
            console.error("Lỗi lấy danh sách phòng:", error);
            errorMessage.value = "Không thể tải danh sách phòng họp.";
        } finally {
            loading.value = false;
        }
    };
    // Gọi API khi component được khởi tạo
    onMounted(() => {
        fetchRooms();
    });
</script>

<template>
    <Header />
    <main class="home-customer">
        <div class="home-customer-content">
            <h1 class="page-title">
                Danh sách phòng họp
            </h1>

            <!-- Loading -->
            <div v-if="loading">
                Đang tải danh sách phòng...
            </div>

            <!-- Error -->
            <div v-else-if="errorMessage">
                {{ errorMessage }}
            </div>

            <!-- Room list -->
            <div v-else class="room-list">
                <CardRoom
                    v-for="room in rooms"
                    :key="room.room_id"
                    :room="room"
                />

                <p v-if="rooms.length === 0">
                    Hiện chưa có phòng họp nào.
                </p>
            </div>
        </div>
    </main>
</template>

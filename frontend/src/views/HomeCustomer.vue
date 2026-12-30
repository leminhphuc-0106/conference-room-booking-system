<script setup>
import Header from '../components/Header.vue'
import CardRoom from '../components/CardRoom.vue'
</script>

<template>
    <Header />

    <main class="home-customer">
        <div class="home-customer-content">
            <h1 class="page-title">Danh sách phòng họp</h1>

            <div class="room-list">
                <CardRoom roomName="Meeting Room A" :capacity="10" />
                <CardRoom roomName="Meeting Room B" :capacity="20" />
                <CardRoom roomName="Meeting Room C" :capacity="15" />
            </div>
        </div>
    </main>
</template>
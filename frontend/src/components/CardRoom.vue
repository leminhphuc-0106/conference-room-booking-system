<script setup>
import { computed, ref, watch } from 'vue'
import { Maximize2, Users } from 'lucide-vue-next'
import placeholderImage from '@/assets/room-placeholder.svg'

const props = defineProps({
    room: {
        type: Object,
        required: true
    }
})

const imageFailed = ref(false)

const imageUrl = computed(() => {
    if (imageFailed.value) return placeholderImage

    const images = props.room.images ?? []
    const image = images.find(img => img.ri_is_primary) ?? images[0]
    const url = image?.ri_url

    if (!url) return placeholderImage
    if (/^https?:\/\//.test(url) || url.startsWith('/')) return url

    return `/uploads/${url.replace(/^uploads\//, '')}`
})

watch(
    () => props.room?.images,
    () => {
        imageFailed.value = false
    }
)

const statusLabel = computed(() => {
    const status = String(props.room.room_status ?? '').toLowerCase()

    if (status === 'available') return 'Còn trống'
    if (status === 'unavailable' || status === 'maintenance') return 'Tạm ngưng'

    return props.room.room_status || 'Đang cập nhật'
})

const statusClass = computed(() => {
    const status = String(props.room.room_status ?? '').toLowerCase()

    if (status === 'available') return 'is-available'
    if (status === 'unavailable' || status === 'maintenance') return 'is-unavailable'

    return ''
})

const capacity = computed(() => props.room.room_type_detail?.room_type_capacity)
const area = computed(() => props.room.room_area)
</script>

<template>
    <article class="room-card">
        <div class="room-card-media">
            <img
                :src="imageUrl"
                :alt="room.room_name"
                loading="lazy"
                @error="imageFailed = true"
            />
            <span class="room-card-status" :class="statusClass">
                {{ statusLabel }}
            </span>
        </div>

        <div class="room-card-body">
            <div class="room-card-heading">
                <h3 class="room-card-title">{{ room.room_name }}</h3>
                <span v-if="room.room_type_detail?.room_type_name" class="room-card-type">
                    {{ room.room_type_detail.room_type_name }}
                </span>
            </div>

            <div class="room-card-meta">
                <span v-if="capacity" class="room-card-meta-item">
                    <Users :size="16" :stroke-width="2" />
                    {{ capacity }} người
                </span>
                <span v-if="area" class="room-card-meta-item">
                    <Maximize2 :size="16" :stroke-width="2" />
                    {{ area }} m²
                </span>
            </div>

            <p class="room-card-description">
                {{ room.room_description || 'Chưa có mô tả cho phòng họp này.' }}
            </p>
        </div>
    </article>
</template>


import { createRouter, createWebHistory } from 'vue-router'

import HomeCustomer from '../views/HomeCustomer.vue'
// import RoomList from '../views/RoomList.vue'
// import RoomDetail from '../views/RoomDetail.vue'
import Login from '../views/Login.vue'
import Register from '../views/Register.vue'
// import MyBookings from '../views/MyBookings.vue'
// import AdminDashboard from '../views/AdminDashboard.vue'

const routes = [
    {
        path: '/',
        name: 'Home',
        component: HomeCustomer
    },
    // {
    //     path: '/rooms',
    //     name: 'RoomList',
    //     component: RoomList
    // },
    // {
    //     path: '/rooms/:id',
    //     name: 'RoomDetail',
    //     component: RoomDetail
    // },
    {
        path: '/login',
        name: 'Login',
        component: Login
    },
    {
        path: '/register',
        name: 'Register',
        component: Register
    }
    // {
    //     path: '/my-bookings',
    //     name: 'MyBookings',
    //     component: MyBookings
    // },
    // {
    //     path: '/admin',
    //     name: 'AdminDashboard',
    //     component: AdminDashboard
    // }
]

const router = createRouter({
    history: createWebHistory(),
    routes
})

export default router

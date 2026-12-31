
import createApiClient from "./api.service";

class RoomService {
    constructor(baseUrl = "/api/rooms") {
        this.api = createApiClient(baseUrl);
    }

    // Lấy danh sách tất cả phòng họp
    async getAll() {
        return (await this.api.get("/")).data;
    }

    // Lấy thông tin phòng họp theo ID
    async get(id) {
        return (await this.api.get(`/${id}`)).data;
    }

    // Tạo phòng họp mới
    async create(data) {
        return (await this.api.post("/", data)).data;
    }

    // Cập nhật thông tin phòng họp
    async update(id, data) {
        return (await this.api.put(`/${id}`, data)).data;
    }

    // Xóa phòng họp theo ID
    async delete(id) {
        return (await this.api.delete(`/${id}`)).data;
    }

    // Xóa tất cả phòng họp
    async deleteAll() {
        return (await this.api.delete("/")).data;
    }
}

export default new RoomService();

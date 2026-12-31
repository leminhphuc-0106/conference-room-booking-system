import axios from "axios";

// Cấu hình HTTP mặc định
const commonConfig = {
    headers: {
        "Content-Type": "application/json",
        Accept: "application/json",
    },
};

// Hàm khởi tạo Axios Instance
const createApi = (baseURL = "/api") => {
    const api = axios.create({
        baseURL,
        ...commonConfig,
        timeout: 10000,
    });

    return api;
};

export default createApi;
